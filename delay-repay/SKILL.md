---
name: delay-repay
license: MPL-2.0
description: Claim Delay Repay (the UK rail scheme that pays back part of a ticket when a train arrives late) from Avanti West Coast. Finds the train from what the user says or from their calendar and booking email, looks up how late it arrived from open train data, confirms the train back, says what percentage of the ticket is owed, then asks for the details the claim form needs and fills in Avanti's online form in Chrome up to the review page, leaving the final submit to the user. Use whenever the user types /delay-repay, says a train was late, delayed or cancelled, asks whether they can claim or how much they are owed for a train journey, asks to check how late a train was, or asks to claim compensation from Avanti West Coast.
---

# Delay Repay

The user gives a train (from, to, date, time) or points at one ('my train yesterday'). Find it, look up the delay, say what is owed, collect the details and fill in the claim form.

Two ways to run it:

- **Check** ('was my train late?', 'how much can I claim?', `/delay-repay check ...`): steps 1 to 3, then stop. Open no form.
- **Claim** (`/delay-repay ...`, 'claim it'): steps 1 to 6.

The rules, the bands and every field of the form are in `references/avanti.md`. Read it before step 3. If the form has changed, write what is new into that file in the skill's source folder, not into an installed copy that the next install replaces.

## 1. Find the journey

You need four things: the station the user got on at, the station they got off at, the date, and the scheduled departure time.

Take them in any form the user types: 'MAN to EUS', 'Manchester to London', 'last Fri', 'yesterday', '17:50', '17.50', '5:50pm', 'around 6'. Work out the date from today's date. For a city with several stations, take the one Avanti uses (Manchester Piccadilly, London Euston, Liverpool Lime Street, Birmingham New Street, Glasgow Central). Ask only for what is missing.

If the user points at a trip ('my train yesterday', 'it's in my calendar'), look it up:

1. **Connectors.** Use the calendar and email tools in this session, if there are any. Check every calendar the user has.
2. **Chrome.** With no connector, use Claude in Chrome to open the calendar or email site the user names (Google Calendar, Gmail, Outlook), where they are already signed in. If they are signed out, ask them to sign in. Never do it for them.
3. **Neither.** Ask the user to type the train or attach the booking.

In email, search for the travel date and the stations, or for 'Avanti', 'Trainline', 'e-ticket' or 'booking confirmation'. Open only the messages that match this journey, and change nothing. The booking gives the stations, times, operator, ticket type and booking reference.

Claim for the train that was booked or planned, even if the user ended up on a later one.

## 2. Look up the train

One command gives every train between two stations on one day. Change the two stations and both dates (DD/MM/YYYY). The station names must be spelled exactly as in the list in `references/avanti.md`, code included.

```bash
curl -sSG -m 30 https://www.recenttraintimes.co.uk/Home/Search --data-urlencode 'Fr=Manchester Piccadilly (MAN)' --data-urlencode 'To=London Euston (EUS)' -d 'dtFr=17/12/2026&dtTo=17/12/2026' -d 'Op=Srch&TimTyp=D&TimDay=A&Days=Al&TimPer=Cu&ShwTim=AvAr&MxArCl=5&TOC=All&ArrSta=5&MetAvg=Mea&MetSpr=RT&MxScDu=&MxSvAg=&MnScCt=' | tr -d '\r\n' | sed 's/<\/tr>/~/g' | tr '~' '\n' | grep 'ServiceId=' | sed -E 's/<\/td>/|/g; s/<[^>]*>//g; s/ *\| */|/g; s/^ +//' | cut -d'|' -f1-3,7- | sed -E 's/\|+/|/g'
```

Each line is one train: operator, scheduled departure, scheduled arrival, then the actual arrival with the minutes late.

```
VT|16:54|19:09|19:26 17L|
```

`VT` is Avanti West Coast. `17L` is 17 minutes late, `RT` is on time or a few minutes early, `CANC/NR` is cancelled (or, rarely, ran with no report), and an empty last field means no data. Copy the figure from the line. Never estimate it.

- **No train at that time.** Pick the one the booking shows, or show the nearest departures and ask.
- **Cancelled train.** The delay is the actual arrival of the next train the user could take, measured against the booked arrival.
- **A change of trains.** Run the command once per leg. The delay is measured at the last station: the actual arrival there, on the train the user really caught, against the booked arrival.
- **No data.** Say so. The site keeps about six months.
- **No lines at all.** Check the station names and the date. If they are right, the site is having trouble: do the same as when it doesn't answer.
- **The site doesn't answer in 30 seconds.** Wait a minute and try once more, then tell the user it is down. Send one request at a time.
- **The command can't run** (Windows without Git Bash, for example). Do the same search on https://www.recenttraintimes.co.uk in Chrome. Read the column for the travel date and ignore 'Average', which shows a made-up delay for a cancelled train.

## 3. Confirm the train and say what is owed

Show one short block, then ask whether this is the right train:

- the train: weekday and date, departure and arrival stations and times, operator
- scheduled arrival, actual arrival and minutes late
- the band and the percentage for the user's ticket type (single and return if you don't know it yet), and the amount in pounds if the ticket price is known
- the last day to claim (28 days after the journey)
- the source: Recent Train Times, with the Network Rail line from `references/avanti.md`

Then:

- **Under 15 minutes:** nothing is owed. Say so and stop.
- **Close to a band edge** (13 to 16, 28 to 31, 58 to 61 or 118 to 121 minutes): say that Avanti's own record decides, and give the percentage on each side of the edge for the user's ticket type.
- **Two single tickets for an out-and-back trip** are not a return: the percentage applies to the price of the delayed leg only.
- **Not an Avanti train:** name the operator to claim from and stop. This skill fills Avanti's form only.

In check mode, stop here.

## 4. Collect what the form needs

The user's name, email and address come from their Delay Repay account. The rest is in the booking email and the e-ticket.

Find the e-ticket PDF or the booking receipt yourself, in the same places as step 1. Show the user what you found: the file name, who sent it and when, the journey, the ticket type and the price. Ask whether it is the right one before you download it. If there are several, list them. If you find none, or can't download it, ask the user to attach the file.

Ask for anything else that is missing in that same message, so the user answers once.

| Needed | Where it comes from |
|---|---|
| Travel date, from, to, scheduled departure | Steps 1 and 2 |
| Delay band | Step 2. The form does not look it up |
| One ticket or more than one | The booking |
| Ticket medium: paper, smartcard, e-ticket | The booking |
| Ticket duration: single, return, a season type | The e-ticket |
| Ticket price in pounds | The e-ticket, not a booking total in another currency |
| Ticket number or booking reference | The e-ticket |
| The e-ticket PDF, or a booking receipt | The booking email's attachment, once the user has confirmed it |
| How to be paid | A method saved on the account, or the user's choice |

## 5. Fill in the form (Chrome)

Use Claude in Chrome. `references/avanti.md` has each step's fields and quirks.

1. Open `https://delayrepay.avantiwestcoast.co.uk/`. If it shows 'Log in to claim Delay Repay', ask the user to sign in, or to register if they have no Delay Repay account. Wait for them. Never type the password.
2. Open 'Claim history' and check there is no claim for this journey already.
3. Open 'Make a claim' and fill the Journey and Ticket steps.
4. On the Compensation step, use a method already saved on the account. If there is none, stop: the user picks one and types the bank or card details.
5. Stop on the Review step. Show the user every value on it and tell them to check it and click 'Submit claim' themselves. Never click it: it declares the details are true and agrees to the scheme's terms.

## 6. Report

A few short lines: the train, the delay, the percentage and amount, where the form was left, and anything left for the user. Once they have submitted, 'Claim history' shows the claim's reference and status. Close the Chrome tabs you opened, but leave the claim's tab open until the user has submitted.

## Rules

- Claim only what the data shows. Never round a delay up into a higher band, and never change the train to one that was later.
- One claim per ticket per journey.
- Never enter a password, a one-time code, or a bank or card number.
- Don't repeat bank details from the review page in chat.
- On cookie banners, choose the option that refuses non-essential cookies.
- If a site shows a human check, leave the tab open, tell the user, and carry on once they say it is done.
