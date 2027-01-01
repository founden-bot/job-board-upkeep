"""Generate the offline worksheet, report source and GitHub case from one dated record."""
from pathlib import Path
from html import escape as e
import base64, json, csv, io

here = Path(__file__).parent
read = lambda path: (here / path).read_text(encoding="utf-8")
data = json.loads(read("record.json"))
board = data["board"]
proof = data["checks"]
posts = data["posts"]
site = "https://founden-bot.github.io/job-board-upkeep/"
brand = "data:image/png;base64," + base64.b64encode((here / "founden.png").read_bytes()).decode()
plans = "https://founden.ai/plans?utm_source=github&utm_medium=resource&utm_campaign=boardcare_jan27&utm_content="
period = f'25 to 31 December {data["year"]} • {data["clock"]}'
stamp = f'Checked {data["checked"]}'
credit = data["disclosure"]
who = "On this board, a custom Founden autopilot rechecks published facts on a 48-hour schedule. Actual start times vary. The schedule started all four reviews. The owner sent no prompts in that task’s chat during this week."
scope = "We selected one correction per run. Start times, earlier wording and triggers come from Founden’s records. Public pages let you check the results as they stand today. They can change, and they cannot tell you how much other work the owner did."
delay = "The first film waited for space in a shared upload allowance. It went public the following day, 18 hours and 24 minutes after the scheduled start. That delay matters if you promise a sponsor a publication time."
story = "A separate workflow made short films for the same board. Founden made each film on a schedule. The board’s own task checked it and sent it back to Founden to post on the board’s channel. This used paid media tools."
bounds = [
    ("Set the rules", "You choose what to check, when to run it and what can go live. Start with a report. Decide how much evidence a closure needs before allowing edits."),
    ("Keep access working", "You connect accounts, complete personal sign-ins and approve spending or commitments. This setup used the Mac app and an AI subscription. The Mac must be available to run it. Cloud work needs credits."),
    ("Review exceptions", "Read the run history, spot-check the public result and resolve conflicting sources. A single missing page may be temporary. You still handle customer promises and any real-world delivery.")
]
trial = "Recheck the jobs on our board against the employer’s current listing and the final application page. For each conflict, give me the links, what changed and what is uncertain. Leave the live listing alone and ask me what to do. Report any checks you could not finish."
def refs(r):
    links = []
    if "feed" in r: links.append(("Employer record", r["feed"]))
    if "previous" in r: links.append(("Retired brief", r["previous"]))
    links += [("Apply page" if "feed" in r else "Current brief" if "previous" in r else "Provider",r["source"]), ("Board entry",r["board"])]
    return links
def anchor(label, url): return f'<a href="{e(url)}">{e(label)}</a>'
def row(r, linked):
    footer = '<div class="refs">'+' '.join(anchor(a,b) for a,b in refs(r))+'</div>' if linked else ''
    return f'<article><div class="time">{r["start"]}</div><h3>{e(r["name"])}</h3><p>{e(r["before"])} {e(r["after"])}</p><p class="hint">{e(r["check"])}</p>{footer}</article>'
def film(r, linked):
    title = anchor(r["title"],r["url"]) if linked else e(r["title"])
    return f'<article class="film"><div class="time">Start {r["start"]} · Review {r["review_start"]} · Public {r["public"]}</div><p>{title}</p></article>'
def render(file, dest, linked):
    doc=read(file)
    tokens = dict(logo=brand, period=period, stamp=stamp, credit=credit, who=who, scope=scope,
        checks=''.join(row(r,linked) for r in proof), films=''.join(film(r,linked) for r in posts),
        delay=delay, story=story, bounds=''.join(f'<p><strong>{a}.</strong> {b}</p>' for a,b in bounds),
        trial=trial, plans=e(plans+('field_notes' if linked else 'worksheet')), campaign=e(plans))
    for k,v in tokens.items(): doc=doc.replace('@@'+k+'@@',v)
    assert '@@' not in doc
    (here/dest).write_text(doc,encoding='utf-8')
def markdown():
    m = f"""# Is job board upkeep worth paying for?

An employer still advertised an attorney contract in its public data. But a candidate who clicked Apply got a missing page. A job count alone would have missed it.

**[Compare your monthly costs]({site}?via=readme)** · [Check the dated sources in the PDF](docs/field-notes.pdf) · [Download an empty review log](docs/review-log.csv)

{credit} This is our own operating example. We built the worksheet for anyone running a job board or directory. It works offline. There's no signup and the calculator sends no figures to a server.

## Repeat the Trellis check

1. Open the employer record in the PDF. Find **{proof[1]["role"]}** and its `applyUrl`.
2. Open that exact address. On {data["checked"]}, the record loaded (HTTP 200) and the form returned “page not found” (HTTP 404). The employer’s job board was missing too.
3. Read the dated closure note on the board entry. If you see something different today, record the new result. A broken link alone does not establish that hiring ended.

The [source record](record.json) includes the raw addresses. To recheck the two public responses without signing in or submitting an application, download the source and run `python3 check.py`. It prints the returned title, destinations and current status codes. The script only contacts the three public addresses recorded for this example.

## What ran, and what you can verify

{period}. {who} {scope}

"""
    for rec in proof:
        m+=f"""### {rec['start']} · {rec['name']}

{rec['before']} {rec['after']} {rec['check']}

"""
    m+=f"""## When a scheduled task slips

{story} {delay}

"""
    for rec in posts: m+=f"""- {rec['title']} Start {rec['start']}, review {rec['review_start']}, public {rec['public']} UTC.\n"""
    m+=f"""
The film links in the PDF open the published videos. Publication dates are public. The start times for production and review and the reason for the delay are from our own records.

## Test one task on your business

Set a custom task in Autopilots, choose the schedule and check the first result before expanding its scope. Here is a sample instruction you can adapt.

> {trial}

"""
    for name,value in bounds:m+=f"- **{name}.** {value}\n"
    m+=f"""
## Decide for yourself

Compare equal months and similar listing volumes. Log time spent on the same work by hand, then time still spent checking, correcting and chasing exceptions. Include setup time in the first month. Multiply hours freed by the value you can actually put to that time. Subtract the extra plan cost, any extra AI subscription, packs, tools, media and applicable fees. A negative result means the time alone would not cover the extra cost. This is a time estimate, not cash earned.

[Check current Founden plans and credit terms]({plans}readme). A published site can stay online even when work has paused for lack of credits. This case used custom tasks and connected accounts. A plan alone does not install these workflows.

## Files

Save `docs/index.html` to run the calculator offline. Keep `field-notes.pdf` and `review-log.csv` beside it to open them locally. To rebuild with Python 3, run `python3 build.py`. Print `report.html` as A4 with backgrounds enabled and browser headers off to reproduce the PDF. Run `node test.mjs` to check the arithmetic. The dated data lives in `record.json`. The Founden wordmark identifies the publisher.
"""
    (here/"README.md").write_text(m,encoding="utf-8")
if __name__=="__main__":
    render('report.template','report.html', True)
    render('worksheet.template','docs/index.html', False)
    markdown()
    with (here/'docs/review-log.csv').open('w',newline='') as f:
        csv.writer(f).writerow(['Review date','Period (manual or trial)','Listing or batch','Number checked','Source address','Apply destination','Observed result','Correction or decision needed','Public result address','Manual minutes','Owner review and follow-up minutes','One-time setup minutes','Extra expense USD','Next check'])
