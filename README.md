# Avanti Delay Repay, with Claude

Was your Avanti West Coast train 15 minutes late or more? You can get part of your ticket money back. The scheme is called Delay Repay.

Tell Claude which train you took. It looks up how late the train was, says what you are owed, and fills in Avanti's claim form. You check the form and click 'Submit claim' yourself.

## Install

You need [Claude Code](https://code.claude.com/docs/en/overview), either in the terminal or in the Code tab of the Claude desktop app.

**Easiest:** paste this into Claude Code:

```
Install the delay-repay skill for me, using the install command in https://github.com/ermiyaeskandary/delay-repay
```

**Or** run this in the terminal (Mac or Linux):

```bash
mkdir -p ~/.claude/skills && curl -fsSL https://github.com/ermiyaeskandary/delay-repay/archive/main.tar.gz | tar -xz -C ~/.claude/skills --strip-components=1 delay-repay-main/delay-repay
```

Then start a new Claude Code session. To update later, do the same again.

## Use

Tell Claude your train in whatever way is easiest:

```
/delay-repay MAN to EUS, 17 Dec, 16:54
/delay-repay Manchester to London, last Friday, the 17:54
/delay-repay my train yesterday, it's in my Google Calendar
/delay-repay my train to London last week, the booking is in my Gmail
```

Only want to know how late it was and what you are owed? Add `check`, and Claude stops before the claim form:

```
/delay-repay check MAN to EUS, yesterday, 16:54
```

### Let Claude find your train and ticket

Claude can find the train in your calendar or email. It can also find your e-ticket PDF or booking receipt, and asks you if it is the right one before using it. Either of these works:

- **Connectors:** turn on [Google Calendar and Gmail](https://support.claude.com/en/articles/10166901-use-google-workspace-connectors) in Claude.
- **Your browser:** install the [Claude in Chrome](https://code.claude.com/docs/en/chrome) extension, and sign in to your calendar and email in Chrome.

With neither, type your train and attach the ticket yourself.

## To fill in the form, you also need

- The [Claude in Chrome](https://code.claude.com/docs/en/chrome) extension, which lets Claude use your browser. It needs a paid Claude plan.
- An account on [Avanti's Delay Repay site](https://delayrepay.avantiwestcoast.co.uk/). It is separate from the account you buy tickets with.

Claude never types your password or your bank or card details, and it never submits the claim.

## What you are owed

| Minutes late | Single ticket | Return ticket | Season ticket (one journey's share) |
|---|---|---|---|
| 15 to 29 | 25% | 12.5% | 25% |
| 30 to 59 | 50% | 25% | 50% |
| 60 to 119 | 100% | 50% | 100% |
| 120 or more | 100% | 100% | 100% |

Claim within 28 days of the journey. Both the table and the 28 days come from [Avanti's Passenger's Charter 2026](https://www.avantiwestcoast.co.uk/-/media/avanti-pdfs/avanti-policies/2026/passenger-charter-2026.pdf#page=5), page 9.

## If something goes wrong

- **`/delay-repay` is not there:** start a new session, or type `/reload-skills`.
- **Avanti shows a slightly different delay:** Avanti's own record decides. It can differ by a minute from the data used here.
- **Anything else:** [open an issue](https://github.com/ermiyaeskandary/delay-repay/issues).

## Licence

Copyright 2026 ermiyaeskandary. You can use this for anything, including at work or in something you sell. If you change these files and pass them on, share your changed files under the same licence, so everyone else can use them too. The full terms are in [LICENSE](LICENSE) (Mozilla Public License 2.0).

## About

This is an unofficial tool, not made by or linked to Avanti West Coast, National Rail or Recent Train Times.

Train times come from [Recent Train Times](https://www.recenttraintimes.co.uk/), a free website. Each lookup asks it for one page; please keep it that way.

Contains information of Network Rail Infrastructure Limited licensed under the following licence: [Network Rail Infrastructure Limited Data Feeds Licence](https://www.networkrail.co.uk/who-we-are/transparency-and-ethics/transparency/open-data-feeds/network-rail-infrastructure-limited-data-feeds-licence)
