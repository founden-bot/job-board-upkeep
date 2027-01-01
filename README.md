# Is job board upkeep worth paying for?

An employer still advertised an attorney contract in its public data. But a candidate who clicked Apply got a missing page. A job count alone would have missed it.

**[Compare your monthly costs](https://founden-bot.github.io/job-board-upkeep/?via=readme)** · [Check the dated sources in the PDF](docs/field-notes.pdf) · [Download an empty review log](docs/review-log.csv)

Founden’s founder also runs AITraining.jobs, the job board in this case. This is our own operating example. We built the worksheet for anyone running a job board or directory. It works offline. There's no signup and the calculator sends no figures to a server.

## Repeat the Trellis check

1. Open the employer record in the PDF. Find **REMOTE Document Review / Verdict Classification Attorney** and its `applyUrl`.
2. Open that exact address. On 1 January 2027, the record loaded (HTTP 200) and the form returned “page not found” (HTTP 404). The employer’s job board was missing too.
3. Read the dated closure note on the board entry. If you see something different today, record the new result. A broken link alone does not establish that hiring ended.

The [source record](record.json) includes the raw addresses. To recheck the two public responses without signing in or submitting an application, download the source and run `python3 check.py`. It prints the returned title, destinations and current status codes. The script only contacts the three public addresses recorded for this example.

## What ran, and what you can verify

25 to 31 December 2026 • UTC. On this board, a custom Founden autopilot rechecks published facts on a 48-hour schedule. Actual start times vary. The schedule started all four reviews. The owner sent no prompts in that task’s chat during this week. We selected one correction per run. Start times, earlier wording and triggers come from Founden’s records. Public pages let you check the results as they stand today. They can change, and they cannot tell you how much other work the owner did.

### 25 Dec 01:42 · Prolific

The board listed 52 eligible countries and territories. The list fell to 50. The board updated the country guide to match. Count the rows in the eligibility table.

### 27 Dec 02:06 · Trellis

A feed still showed an attorney contract. The employer’s application form and board both returned 404. The board marked the contract closed and kept the old pay as history. Its job list caught up separately. Find the applyUrl in the public record. The record returned 200, but that address returned 404 (page missing).

### 28 Dec 23:05 · Toloka

A profile described 6,000+ active contributors. The new wording attributes a network of 10,000+ domain experts to Toloka. The two labels cover different groups, so this cannot show growth. Look for “10k+” in the description of its expert network.

### 31 Dec 02:38 · Wirestock

The profile cited two photo projects as pay examples. One brief had disappeared. The board retired Project Vertex as a current example. It kept the $5 rate per approved set on the separate restoration brief. Compare the old Project Vertex page with the last line of the restoration brief.

## When a scheduled task slips

A separate workflow made short films for the same board. Founden made each film on a schedule. The board’s own task checked it and sent it back to Founden to post on the board’s channel. This used paid media tools. The first film waited for space in a shared upload allowance. It went public the following day, 18 hours and 24 minutes after the scheduled start. That delay matters if you promise a sponsor a publication time.

- The World's First Robot Hotel Fired Its Robots. One Kept Answering a Man's Snoring. Start 29 Dec 20:09, review 29 Dec 20:40, public 30 Dec 14:33 UTC.
- He Used an Invisible AI to Pass Amazon's Coding Interview. Then Job Tests Changed. Start 30 Dec 18:26, review 30 Dec 18:50, public 30 Dec 19:57 UTC.
- An AI Was Asked About Taking Actors' Jobs. It Answered in His Voice. Start 31 Dec 19:24, review 31 Dec 21:46, public 31 Dec 21:54 UTC.

The film links in the PDF open the published videos. Publication dates are public. The start times for production and review and the reason for the delay are from our own records.

## Test one task on your business

Set a custom task in Autopilots, choose the schedule and check the first result before expanding its scope. Here is a sample instruction you can adapt.

> Recheck the jobs on our board against the employer’s current listing and the final application page. For each conflict, give me the links, what changed and what is uncertain. Leave the live listing alone and ask me what to do. Report any checks you could not finish.

- **Set the rules.** You choose what to check, when to run it and what can go live. Start with a report. Decide how much evidence a closure needs before allowing edits.
- **Keep access working.** You connect accounts, complete personal sign-ins and approve spending or commitments. This setup used the Mac app and an AI subscription. The Mac must be available to run it. Cloud work needs credits.
- **Review exceptions.** Read the run history, spot-check the public result and resolve conflicting sources. A single missing page may be temporary. You still handle customer promises and any real-world delivery.

## Decide for yourself

Compare equal months and similar listing volumes. Log time spent on the same work by hand, then time still spent checking, correcting and chasing exceptions. Include setup time in the first month. Multiply hours freed by the value you can actually put to that time. Subtract the extra plan cost, any extra AI subscription, packs, tools, media and applicable fees. A negative result means the time alone would not cover the extra cost. This is a time estimate, not cash earned.

[Check current Founden plans and credit terms](https://founden.ai/plans?utm_source=github&utm_medium=resource&utm_campaign=boardcare_jan27&utm_content=readme). A published site can stay online even when work has paused for lack of credits. This case used custom tasks and connected accounts. A plan alone does not install these workflows.

## Files

Save `docs/index.html` to run the calculator offline. Keep `field-notes.pdf` and `review-log.csv` beside it to open them locally. To rebuild with Python 3, run `python3 build.py`. Print `report.html` as A4 with backgrounds enabled and browser headers off to reproduce the PDF. Run `node test.mjs` to check the arithmetic. The dated data lives in `record.json`. The Founden wordmark identifies the publisher.
