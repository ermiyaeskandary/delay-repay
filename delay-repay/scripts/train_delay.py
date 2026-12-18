#!/usr/bin/env python3
"""Look up how late a UK train arrived at a station, and the Avanti West Coast Delay Repay band.

Reads Recent Train Times (recenttraintimes.co.uk), an open site that needs no account.

    python3 -I train_delay.py --from MAN --to EUS --date 2026-12-17 --time 16:54
"""

import argparse
import datetime as dt
import html
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

RECENT = "https://www.recenttraintimes.co.uk"
# Required by the Open Government Licence that Network Rail's data is published under.
ATTRIBUTION = (
    "Contains information of Network Rail Infrastructure Limited licensed under the following licence: "
    "https://www.networkrail.co.uk/who-we-are/transparency-and-ethics/transparency/open-data-feeds/network-rail-infrastructure-limited-data-feeds-licence"
)
USER_AGENT = "Mozilla/5.0 (compatible; train-delay-lookup)"
AVANTI = "VT"

# Avanti West Coast bands: (minutes from, label, % of a single, % of a return)
BANDS = [
    (120, "120 minutes or more", 100, 100),
    (60, "60 to 119 minutes", 100, 50),
    (30, "30 to 59 minutes", 50, 25),
    (15, "15 to 29 minutes", 25, 12.5),
]
EDGE_MARGIN = 2


def fetch(url):
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.read().decode("utf-8", errors="replace")


def text(fragment):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", fragment))).strip()


def cells(row):
    return [text(cell) for cell in re.findall(r"<td[^>]*>(.*?)</td>", row, re.S)]


def minutes(clock):
    hours, mins = clock.split(":")
    return int(hours) * 60 + int(mins)


def late_by(scheduled, actual):
    # Times carry no date, so a gap over 12 hours is read as crossing midnight.
    gap = (minutes(actual) - minutes(scheduled)) % 1440
    return gap - 1440 if gap > 720 else gap


def resolve_station(query, names):
    wanted = query.strip().lower()
    for name in names:
        if name.lower().endswith(f"({wanted})") or name.rsplit(" (", 1)[0].lower() == wanted:
            return name
    close = [name for name in names if wanted in name.lower()]
    if len(close) == 1:
        return close[0]
    hint = "; ".join(close[:12]) if close else "no station has that name or code"
    sys.exit(f"Station '{query}' is not clear: {hint}")


def day_services(origin, destination, day):
    date = day.strftime("%d/%m/%Y")
    query = urllib.parse.urlencode({
        "Op": "Srch", "Fr": origin, "To": destination, "TimTyp": "D", "TimDay": "A",
        "Days": "Al", "TimPer": "Cu", "dtFr": date, "dtTo": date, "ShwTim": "AvAr",
        "MxArCl": "5", "TOC": "All", "ArrSta": "5", "MetAvg": "Mea", "MetSpr": "RT",
        "MxScDu": "", "MxSvAg": "", "MnScCt": "",
    })
    url = f"{RECENT}/Home/Search?{query}"
    services = []
    for row in re.findall(r"<tr>(.*?)</tr>", fetch(url), re.S):
        row_cells = cells(row)
        if len(row_cells) < 7 or not re.fullmatch(r"\d\d:\d\d", row_cells[1]):
            continue
        service_id = re.search(r"ServiceId=(\d+)", row)
        arrived = re.match(r"\d\d:\d\d", row_cells[-1])
        services.append({
            "operator": row_cells[0],
            "departs": row_cells[1],
            "due": row_cells[2],
            "arrived": arrived.group(0) if arrived else None,
            "cancelled": "CANC" in row_cells[-1],
            "service_id": service_id.group(1) if service_id else None,
        })
    return services, url


def service_details(service_id):
    url = f"{RECENT}/Home/Service?ServiceId={service_id}"
    page = fetch(url)
    ids = re.search(r"IDs:</td><td>(.*?)</td>", page, re.S)
    operator = re.search(r"Operator:</td><td>(.*?)</td>", page, re.S)
    id_list = text(ids.group(1)).split() if ids else []
    calls = []
    for row in re.findall(r"<tr>(.*?)</tr>", page, re.S):
        row_cells = cells(row)
        if len(row_cells) == 6 and row_cells[0].isdigit():
            calls.append(dict(zip(("station", "due_in", "arrived", "due_out", "departed"), row_cells[1:])))
    return {
        "headcode": id_list[0] if id_list else None,
        "operator_name": text(operator.group(1)) if operator else None,
        "calls": calls,
        "url": url,
    }


def band_for(delay):
    return next((band for band in BANDS if delay >= band[0]), None)


def near_edge(delay):
    return any(-EDGE_MARGIN <= delay - band[0] < EDGE_MARGIN for band in BANDS)


def lookup(args):
    day = dt.date.fromisoformat(args.date)
    time = dt.datetime.strptime(args.time, "%H:%M").strftime("%H:%M")
    names = re.findall(r'"([^"]+ \([A-Z]{3}\))"', fetch(f"{RECENT}/Scripts/Custom/station-list.js"))
    origin = resolve_station(args.origin, names)
    destination = resolve_station(args.destination, names)
    services, search_url = day_services(origin, destination, day)
    train = next((s for s in services if s["departs"] == time), None)
    result = {
        "date": day.isoformat(), "from": origin, "to": destination, "time": time,
        "found": train is not None, "sources": [search_url],
        "departures_that_day": [s["departs"] for s in services],
    }
    if not train:
        return result

    delay = late_by(train["due"], train["arrived"]) if train["arrived"] else None
    result.update(train, delay_minutes=delay)

    if train["service_id"]:
        details = service_details(train["service_id"])
        result["sources"].append(details.pop("url"))
        result.update(details)

    if delay is not None:
        band = band_for(delay)
        result["band"] = band[1] if band else None
        result["single_percent"] = band[2] if band else 0
        result["return_percent"] = band[3] if band else 0
        result["near_band_edge"] = near_edge(delay)

    later = [s for s in services if minutes(s["departs"]) > minutes(time) and s["arrived"]]
    result["later_trains"] = [
        {"departs": s["departs"], "arrived": s["arrived"], "after_booked_arrival": late_by(train["due"], s["arrived"])}
        for s in later[:4]
    ]
    return result


def report(r):
    day = dt.date.fromisoformat(r["date"]).strftime("%a %d %b %Y")
    print(f"Train: {r['time']} {r['from']} to {r['to']}, {day}")
    if not r["found"]:
        listed = ", ".join(r["departures_that_day"]) or "none"
        print(f"No train left at {r['time']} on that day. Departures listed: {listed}")
        return
    print(f"Operator: {r.get('operator_name') or r['operator']}, headcode {r.get('headcode') or 'not known'}")
    print(f"Scheduled arrival: {r['due']}")
    if r["cancelled"]:
        print("Actual arrival: none. The train was cancelled (or, rarely, ran with no report logged).")
    elif r["delay_minutes"] is None:
        print("Actual arrival: no data yet.")
    else:
        d = r["delay_minutes"]
        words = f"{d} minutes late" if d > 0 else "on time" if d == 0 else f"{-d} minutes early"
        print(f"Actual arrival: {r['arrived']} ({words})")
        if r["band"]:
            print(f"Delay Repay band (Avanti West Coast): {r['band']}: "
                  f"{r['single_percent']}% of a single ticket, {r['return_percent']}% of a return ticket")
        else:
            print("Delay Repay band (Avanti West Coast): none, the delay is under 15 minutes")
        if r["near_band_edge"]:
            print(f"Close to a band edge (within {EDGE_MARGIN} minutes): the operator's own record decides.")
    if r["operator"] != AVANTI:
        print("This train was not run by Avanti West Coast: claim from its operator, whose bands may differ.")
    if r.get("calls"):
        print("Calling points (scheduled, then actual):")
        for call in r["calls"]:
            arrive = f"arr {call['due_in']} ({call['arrived'] or 'no report'})" if call["due_in"] else ""
            depart = f"dep {call['due_out']} ({call['departed'] or 'no report'})" if call["due_out"] else ""
            print(f"  {call['station']}: {', '.join(part for part in (arrive, depart) if part)}")
    if r["later_trains"]:
        print(f"Later trains that day, with arrival measured against the booked {r['due']}:")
        for t in r["later_trains"]:
            print(f"  {t['departs']} arrived {t['arrived']} ({t['after_booked_arrival']} minutes after)")
    print("Sources:")
    for url in r["sources"]:
        print(f"  {url}")
    print(ATTRIBUTION)


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--from", dest="origin", required=True, help="station code (MAN) or name")
    parser.add_argument("--to", dest="destination", required=True, help="station code (EUS) or name")
    parser.add_argument("--date", required=True, help="date of travel, YYYY-MM-DD")
    parser.add_argument("--time", required=True, help="scheduled departure from the first station, HH:MM")
    parser.add_argument("--json", action="store_true", help="print the raw result as JSON")
    args = parser.parse_args()
    try:
        result = lookup(args)
    except (urllib.error.URLError, TimeoutError) as error:
        sys.exit(f"Could not reach the train data site: {error}")
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        report(result)
    sys.exit(0 if result["found"] else 1)


if __name__ == "__main__":
    main()
