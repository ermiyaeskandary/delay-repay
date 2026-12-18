---
name: delay-repay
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

- If the user gave them, use them. Ask only for what is missing.
- If the user points at a trip ('yesterday', 'my train to London'), look in every calendar they have and in their email for the booking confirmation. The booking gives the stations, times, operator, ticket type and booking reference, and usually has the e-ticket attached as a PDF.
- Claim for the train that was booked or planned, even if the user ended up on a later one.

## 2. Look up the train

```bash
python3 -I ~/.claude/skills/delay-repay/scripts/train_delay.py --from MAN --to EUS --date 2026-12-17 --time 16:54
```

`--from` and `--to` take a three-letter station code or a station name. `--time` is the scheduled departure from the user's own station. The script prints the operator, the headcode (the train's four-character ID, such as 1A65), the scheduled and actual arrival at the user's station, the minutes late, the Avanti band, every calling point, and the next four trains. Add `--json` for the raw result.

- **No train at that time.** The script lists that day's departures. Pick the one the booking shows, or ask.
- **Cancelled train.** The delay is the arrival of the next train the user could take, measured against the booked arrival. The 'Later trains' lines give that figure.
- **A change of trains.** Run the script once per leg. The delay is measured at the last station: the actual arrival there, on the train the user really caught, against the booked arrival.
- **No data.** Say so. Don't guess a delay.

## 3. Confirm the train and say what is owed

Show one short block, then ask whether this is the right train:

- the train: date, departure and arrival stations and times, operator, headcode
- scheduled arrival, actual arrival and minutes late
- the band and the percentage for the user's ticket type, and the amount in pounds if the ticket price is known
- the last day to claim (28 days after the journey)

Then:

- **Under 15 minutes:** nothing is owed. Say so and stop.
- **Within 2 minutes of a band edge:** say that Avanti's own record decides, and which two outcomes are possible.
- **Two single tickets for an out-and-back trip** are not a return: the percentage applies to the price of the delayed leg only.
- **Not an Avanti train:** name the operator to claim from and stop. This skill fills Avanti's form only.
- **Someone else paid** (an employer, for example): say so once, so the user can check their expenses policy.

In check mode, stop here.

## 4. Collect what the form needs

The user's name, email and address come from their Delay Repay account. Fill the rest from the booking email and the e-ticket, then ask the user once, in one message, for anything still missing.

| Needed | Where it comes from |
|---|---|
| Travel date, from, to, scheduled departure | Steps 1 and 2 |
| Delay band | Step 2. The form does not look it up |
| One ticket or more than one | The booking |
| Ticket medium: paper, smartcard, e-ticket | The booking |
| Ticket duration: single, return, a season type | The e-ticket |
| Ticket price in pounds | The e-ticket, not a booking total in another currency |
| Ticket number or booking reference | The e-ticket |
| The e-ticket PDF, or a booking receipt | The booking email's attachment. Ask before downloading it |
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
