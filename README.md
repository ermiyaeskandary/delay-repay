# delay-repay

An agent skill for Claude Code (and other agents that read the same `SKILL.md` format) that helps you claim Delay Repay from Avanti West Coast. Delay Repay is the UK rail scheme that pays back part of your ticket when a train arrives 15 minutes or more late.

This is an unofficial tool. It is not made by or linked to Avanti West Coast, National Rail or Recent Train Times.

## What it does

1. Finds your train from what you tell it, or from your calendar and booking email if your agent can read them.
2. Looks up how late the train arrived, using open train data.
3. Confirms the train back to you and tells you the percentage of the ticket you are owed, and the last day to claim.
4. Asks once for anything the form still needs.
5. Fills in Avanti's online claim form in Chrome (with the Claude in Chrome extension) and stops on the review page. **It never clicks 'Submit claim'.** You check the details and submit yourself.

It never types a password, a one-time code, or bank or card details. You sign in to the Delay Repay portal yourself.

## What you are owed

Avanti's bands, from its Delay Repay page:

| Delay (minutes) | Single ticket | Return ticket | Season ticket |
|---|---|---|---|
| 15 to 29 | 25% | 12.5% | 25% |
| 30 to 59 | 50% | 25% | 50% |
| 60 to 119 | 100% | 50% | 100% |
| 120 or more | 100% | 100% | 100% |

The delay is measured at your destination, against the scheduled arrival. Claims must be made within 28 days.

## Install

Copy the `delay-repay` folder into your skills folder:

```bash
git clone https://github.com/ermiyaeskandary/delay-repay.git
cp -R delay-repay/delay-repay ~/.claude/skills/
```

Then type `/delay-repay` in a new Claude Code session, or just say a train was late.

It needs Python 3 (standard library only) for the lookup script, and the Claude in Chrome extension for the form.

## Use

```
/delay-repay MAN to EUS, 17 Dec, the 16:54
/delay-repay check my train yesterday
```

`check` only reports the delay and what you are owed, without opening the form.

The lookup script also runs on its own:

```bash
python3 -I delay-repay/scripts/train_delay.py --from MAN --to EUS --date 2026-12-17 --time 16:54
```

`--from` and `--to` take a three-letter station code or a station name. Add `--json` for the raw result.

## Where the delay figures come from

The script reads [Recent Train Times](https://www.recenttraintimes.co.uk/), a free site that publishes Network Rail's open train running data. It makes three requests per lookup. Please keep it that way: the site is run by volunteers.

Avanti decides each claim from its own record, which can differ by a minute from this data. If your delay is close to a band edge, the skill says so.

Contains information of Network Rail Infrastructure Limited licensed under the following licence: [Network Rail Infrastructure Limited Data Feeds Licence](https://www.networkrail.co.uk/who-we-are/transparency-and-ethics/transparency/open-data-feeds/network-rail-infrastructure-limited-data-feeds-licence)

## Limits

- Avanti West Coast only. For another operator's train, the skill tells you who to claim from and stops.
- The form was read in December 2026. If Avanti changes it, the skill reads each page before filling it, and `delay-repay/references/avanti.md` is the place to record what changed.

## Files

| File | What it is |
|---|---|
| `delay-repay/SKILL.md` | The instructions the agent follows |
| `delay-repay/references/avanti.md` | Avanti's rules, the bands and every field of the online form |
| `delay-repay/scripts/train_delay.py` | Looks up a train's scheduled and actual arrival and the band |

## Licence

MIT. See `LICENSE`.
