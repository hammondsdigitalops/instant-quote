# 🧾 Instant Quote — a Claude Skill

Turn a plain-English job description into a **professional, itemized estimate** —
plus a ready-to-send **client email and text** — in about 30 seconds. Built as a
[Claude Skill](https://docs.claude.com), so you run it just by talking to Claude.

> **Try the live demo (no install):** describe a job, watch the estimate build
> itself → **https://claude.ai/code/artifact/fcd95349-1afe-4d6a-8b2a-b4d04ca11a8e**

> **Review-first by design.** It drafts; you approve and send. It never sends
> anything to your client, never invents your prices, and always shows its math.

## Who it's for
Local service businesses that quote jobs all day: **painters, landscapers,
cleaners, mobile detailers, handymen, pressure washers** — any trade where a fast,
professional estimate is the difference between booking the job and losing it.

## What it does
- ✅ **Reads plain English** — "two coats, trim, patch some holes" becomes real line items
- ✅ **Itemizes the job** — labor, materials, equipment, and fees, each priced
- ✅ **Does the money right** — materials markup, tax, subtotal, **total**, all from a script (never guessed)
- ✅ **Splits the deposit** — deposit to book + balance on completion
- ✅ **Writes the client email** — warm, short, ready to send with the total and deposit
- ✅ **Writes the client text** — the 2-line version for owners who quote by text
- ✅ **Protects your margin** — bakes in the prep, trip charges, and haul-off owners forget
- ✅ **Exports** clean files (`estimate.md`, `email.txt`, `text.txt`) with `--export`

## Quick start
```bash
# Print a full estimate + client email + text to the screen:
python quote.py samples/sample-job.json

# Or export ready-to-send files:
python quote.py samples/sample-job.json --export output
```
Or just tell Claude: *"Quote this job"* and describe the work.

## Tailor it to any business
Starting rates for six trades live in [`pricing-book.md`](./pricing-book.md). To fit
a real business, set their actual hourly/crew rate, markup, and tax, and add their
signature line items (trip charge, disposal fee, minimum). Save one spec per
business and the next quote is a 30-second edit.

## Roadmap
- **Level 1 (now):** description → estimate + client email + text. Zero integrations.
- **Level 2 (next):** push the approved total straight to an invoice / payment link
  (Stripe, Square, Jobber) so "approve" becomes "collect the deposit."

## License
MIT — use it, fork it, tailor it for your clients.

---
_Built with Claude. ⭐ the repo if it helped you book a job._
