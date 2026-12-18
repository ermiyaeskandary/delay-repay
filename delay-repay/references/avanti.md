# Avanti West Coast Delay Repay: rules and form

Taken from Avanti's Delay Repay page and claim form. If Avanti's page shows different figures, the page wins: update this file and `BANDS` in `scripts/train_delay.py`.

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

## Delay data

The script reads Recent Train Times, which publishes Network Rail's open data. It makes three requests per lookup: keep it that way. Don't use OpenTrainTimes instead: its robots file asks scripts to stay off its train pages. Avanti decides from its own record, which can differ by a minute.

Anything that shows the figures must carry this line:

> Contains information of Network Rail Infrastructure Limited licensed under the following licence: https://www.networkrail.co.uk/who-we-are/transparency-and-ethics/transparency/open-data-feeds/network-rail-infrastructure-limited-data-feeds-licence
