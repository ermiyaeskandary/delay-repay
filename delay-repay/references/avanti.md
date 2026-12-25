# Avanti West Coast Delay Repay: rules and form

The bands and the 28 days are on page 9 of [Avanti's Passenger's Charter 2026](https://www.avantiwestcoast.co.uk/-/media/avanti-pdfs/avanti-policies/2026/passenger-charter-2026.pdf#page=5). The rest is from its [Delay Repay page](https://www.avantiwestcoast.co.uk/help-and-support/delay-repay) and claim form. If Avanti shows different figures, Avanti's win: update this file.

## Rules

- A claim needs a delay of 15 minutes or more at the passenger's destination, against the scheduled arrival.
- Claims must be made within 28 days of the journey.
- Claim for the train the passenger planned to take, not the later one they caught.
- Planned engineering works that changed the timetable usually mean no compensation.
- Advance tickets bought from Avanti itself may be claimed automatically if the passenger opted into Automated Delay Repay. Check 'Claim history' first.

| Delay (minutes) | Single | Return | Season |
|---|---|---|---|
| 15 to 29 | 25% | 12.5% | 25% |
| 30 to 59 | 50% | 25% | 50% |
| 60 to 119 | 100% | 50% | 100% |
| 120 or more | 100% | 100% | 100% |

The return percentage is of the whole return price. For a season ticket it is of one journey's share: the price divided by 464 (annual), 240 (six months), 120 (quarter), 40 (month) or 10 (week).

## The online form

Portal: `https://delayrepay.avantiwestcoast.co.uk/`. It needs a Delay Repay account, separate from the account that buys tickets. 'Make a claim' has five steps, and picking an answer often moves on by itself.

1. **Your details.** Filled from the account.
2. **Journey.**
   - 'Travel date': click the day in the calendar. Typing into the field garbles the date.
   - 'From' and 'To': type the first letters and click the suggestion.
   - 'Leaving at': the scheduled departure, as HH:MM. Then 'Search' and click the planned train's card.
   - 'Length of delay': pick the band. The form does not look it up.
3. **Ticket.**
   - One ticket or more than one.
   - Type: 'Paper', 'Smartcard', 'E-ticket/M-ticket' or 'Non-Avanti smartcard'.
   - Duration: 'Single', 'Return', or one of the season and rover types.
   - Upload the e-ticket PDF (a phone screenshot is refused) or a booking receipt. 'Price' and 'Ticket number or booking reference' appear after the upload. Then 'Confirm'.
4. **Compensation.** A method saved on the account is used if there is one. Otherwise the user picks one and types the details.
5. **Review.** Every value, then 'Submit claim'. Clicking it agrees to the scheme's terms. Leave it to the user.

The upload tool takes a file from the session's temporary folder, so save the email attachment there first. Take the price from the e-ticket: a travel agent's booking email can show one total for the whole trip.

## Station names

Stations on or near Avanti's routes, spelled as the train data site needs them:

Bangor (Gwynedd) (BNG); Birmingham International (BHI); Birmingham New Street (BHM); Blackpool North (BPN); Carlisle (CAR); Chester (CTR); Chirk (CRK); Colwyn Bay (CWB); Coventry (COV); Crewe (CRE); Edinburgh (EDB); Flint (FLN); Glasgow Central (GLC); Gobowen (GOB); Haymarket (HYM); Holyhead (HHD); Kirkham & Wesham (KKM); Lancaster (LAN); Lichfield Trent Valley (LTV); Liverpool Lime Street (LIV); Liverpool South Parkway (LPY); Llandudno (LLD); Llandudno Junction (LLJ); Lockerbie (LOC); London Euston (EUS); Macclesfield (MAC); Manchester Piccadilly (MAN); Milton Keynes Central (MKC); Motherwell (MTH); Nuneaton (NUN); Oxenholme Lake District (OXN); Penrith (North Lakes) (PNR); Poulton-le-Fylde (PFY); Prestatyn (PRT); Preston (Lancs) (PRE); Rhyl (RHL); Ruabon (RUA); Rugby (RUG); Runcorn (RUN); Sandwell & Dudley (SAD); Shrewsbury (SHR); Stafford (STA); Stockport (SPT); Stoke-on-Trent (SOT); Tamworth (TAM); Telford Central (TFC); Warrington Bank Quay (WBQ); Watford Junction (WFJ); Wellington (Shropshire) (WLN); Wigan North Western (WGN); Wilmslow (WML); Wolverhampton (WVH); Wrexham General (WRX).

For any other station, search the site's own list:

```bash
curl -s https://www.recenttraintimes.co.uk/Scripts/Custom/station-list.js | tr ',' '\n' | grep -i 'windermere'
```

## Delay data

The figures come from Recent Train Times, which publishes Network Rail's open data. Each lookup asks it for one page: keep it that way. Don't use OpenTrainTimes instead: its robots file asks scripts to stay off its train pages. Avanti decides from its own record, which can differ by a minute.

Anything that shows the figures must carry this line:

> Contains information of Network Rail Infrastructure Limited licensed under the following licence: https://www.networkrail.co.uk/who-we-are/transparency-and-ethics/transparency/open-data-feeds/network-rail-infrastructure-limited-data-feeds-licence
