#!/usr/bin/env python3
"""
Instant Quote — deterministic estimate engine for local service businesses.

Reads a job spec (JSON), computes the money with real arithmetic (never LLM
mental math), and renders a client-ready estimate plus a send-ready email and
text message.

Stdlib only. No dependencies. Runs anywhere Python 3.8+ runs.

    python quote.py samples/sample-job.json
    python quote.py my-job.json --export output
"""
import argparse
import json
import sys
from datetime import date, timedelta

CENTS = 2


def money(x):
    """Round to cents the boring, correct way and format as $1,234.56."""
    q = round(float(x) + 1e-9, CENTS)
    return f"${q:,.2f}"


def r2(x):
    return round(float(x) + 1e-9, CENTS)


# Which line-item types get marked up (materials cost you markup; labor is billed
# at your rate already, fees are pass-through). Editable per trade.
VALID_TYPES = {"labor", "material", "equipment", "fee"}
MARKUP_TYPES = {"material", "equipment"}


def compute(spec):
    """Turn a job spec into a fully-priced quote. Pure arithmetic, no guessing."""
    s = spec.get("settings", {})
    tax_rate = float(s.get("tax_rate", 0.0))
    markup_rate = float(s.get("markup_rate", 0.0))
    deposit_rate = float(s.get("deposit_rate", 0.0))
    tax_base = s.get("tax_base", "all")  # "all" or "materials"

    rows = []
    labor = materials = fees = 0.0
    for i, item in enumerate(spec.get("line_items", []), 1):
        itype = (item.get("type") or "labor").lower()
        if itype not in VALID_TYPES:
            raise ValueError(
                f"line item #{i} has unknown type {itype!r}; "
                f"use one of {sorted(VALID_TYPES)}"
            )
        qty = float(item.get("qty", 1))
        rate = float(item.get("rate", 0))
        line_total = r2(qty * rate)
        rows.append({
            "desc": item.get("desc", "(no description)"),
            "type": itype,
            "qty": qty,
            "unit": item.get("unit", ""),
            "rate": rate,
            "total": line_total,
        })
        if itype == "labor":
            labor += line_total
        elif itype == "fee":
            fees += line_total
        else:  # material, equipment
            materials += line_total

    markup_amount = r2(materials * markup_rate)
    subtotal = r2(labor + materials + markup_amount + fees)

    # Discount: flat amount or percent of subtotal.
    disc = spec.get("discount") or {}
    if "percent" in disc:
        discount_amount = r2(subtotal * float(disc["percent"]))
    else:
        discount_amount = r2(float(disc.get("amount", 0)))
    discount_label = disc.get("label", "Discount")

    after_discount = r2(subtotal - discount_amount)

    if tax_base == "materials":
        # Tax materials + their markup only (common where labor is untaxed).
        base = materials + markup_amount
        if subtotal > 0:
            base = r2(base * (after_discount / subtotal))
        tax_amount = r2(base * tax_rate)
    else:
        tax_amount = r2(after_discount * tax_rate)

    total = r2(after_discount + tax_amount)
    deposit = r2(total * deposit_rate)
    balance = r2(total - deposit)

    return {
        "rows": rows,
        "labor": r2(labor),
        "materials": r2(materials),
        "markup_amount": markup_amount,
        "markup_rate": markup_rate,
        "fees": r2(fees),
        "subtotal": subtotal,
        "discount_amount": discount_amount,
        "discount_label": discount_label,
        "tax_rate": tax_rate,
        "tax_amount": tax_amount,
        "total": total,
        "deposit": deposit,
        "deposit_rate": deposit_rate,
        "balance": balance,
    }


def quote_number(spec):
    biz = spec.get("business", {}).get("name", "QUOTE")
    prefix = "".join(c for c in biz.upper() if c.isalnum())[:3] or "EST"
    seq = spec.get("quote_seq", "1001")
    return f"{prefix}-{seq}"


def render_estimate(spec, c):
    biz = spec.get("business", {})
    client = spec.get("client", {})
    job = spec.get("job", {})
    s = spec.get("settings", {})

    today = spec.get("date") or date.today().isoformat()
    valid_days = int(s.get("valid_days", 30))
    try:
        good_until = (date.fromisoformat(today) + timedelta(days=valid_days)).isoformat()
    except ValueError:
        good_until = f"{valid_days} days from issue"

    qn = quote_number(spec)
    L = []
    L.append(f"# Estimate {qn}")
    L.append("")
    head = []
    if biz.get("name"):
        head.append(f"**{biz['name']}**")
    for k in ("phone", "email", "license"):
        if biz.get(k):
            label = "License #" if k == "license" else k.capitalize()
            head.append(f"{label}: {biz[k]}")
    L.append("  \n".join(head))
    L.append("")
    L.append(f"**Prepared for:** {client.get('name', '—')}")
    if client.get("address"):
        L.append(f"**Job address:** {client['address']}")
    if client.get("phone"):
        L.append(f"**Client phone:** {client['phone']}")
    L.append(f"**Date:** {today}   |   **Valid until:** {good_until}")
    L.append("")
    if job.get("title"):
        L.append(f"## {job['title']}")
    if job.get("description"):
        L.append(job["description"])
    L.append("")

    L.append("| # | Description | Type | Qty | Rate | Amount |")
    L.append("|--:|-------------|------|----:|-----:|-------:|")
    for i, row in enumerate(c["rows"], 1):
        qty = f"{row['qty']:g} {row['unit']}".strip()
        L.append(
            f"| {i} | {row['desc']} | {row['type']} | {qty} | "
            f"{money(row['rate'])} | {money(row['total'])} |"
        )
    L.append("")

    L.append("| | |")
    L.append("|---|--:|")
    if c["labor"]:
        L.append(f"| Labor | {money(c['labor'])} |")
    if c["materials"]:
        L.append(f"| Materials | {money(c['materials'])} |")
    if c["markup_amount"]:
        L.append(f"| Materials markup ({c['markup_rate']*100:g}%) | {money(c['markup_amount'])} |")
    if c["fees"]:
        L.append(f"| Fees | {money(c['fees'])} |")
    L.append(f"| **Subtotal** | **{money(c['subtotal'])}** |")
    if c["discount_amount"]:
        L.append(f"| {c['discount_label']} | -{money(c['discount_amount'])} |")
    if c["tax_amount"]:
        L.append(f"| Tax ({c['tax_rate']*100:g}%) | {money(c['tax_amount'])} |")
    L.append(f"| **Total** | **{money(c['total'])}** |")
    if c["deposit"]:
        L.append(f"| Deposit due to book ({c['deposit_rate']*100:g}%) | {money(c['deposit'])} |")
        L.append(f"| Balance on completion | {money(c['balance'])} |")
    L.append("")

    terms = spec.get("terms")
    if terms:
        L.append("### Terms")
        L.append(terms)
        L.append("")
    notes = spec.get("notes")
    if notes:
        L.append("### Notes")
        L.append(notes)
        L.append("")

    L.append("---")
    L.append(
        f"_This is an estimate, not a final invoice. Price is guaranteed through "
        f"{good_until}. Work begins after the deposit is received._"
    )
    return "\n".join(L)


def render_email(spec, c):
    biz = spec.get("business", {})
    client = spec.get("client", {})
    job = spec.get("job", {})
    first = (client.get("name", "there").split() or ["there"])[0]
    title = job.get("title", "your project")
    L = []
    L.append(f"Subject: Your estimate for {title} — {money(c['total'])}")
    L.append("")
    L.append(f"Hi {first},")
    L.append("")
    L.append(
        f"Thanks for having me out. Here's the estimate for {title.lower()}. "
        f"The total comes to {money(c['total'])}, which covers "
        f"{'labor and materials' if c['labor'] and c['materials'] else 'the work described'}."
    )
    if c["deposit"]:
        L.append("")
        L.append(
            f"To get on the schedule I ask for a {money(c['deposit'])} deposit "
            f"({c['deposit_rate']*100:g}%), with the {money(c['balance'])} balance "
            f"due when the job's done and you're happy with it."
        )
    L.append("")
    L.append(
        "The full itemized breakdown is attached. Happy to walk through any line, "
        "adjust the scope, or answer questions — just reply or give me a call."
    )
    L.append("")
    L.append("Looking forward to working with you,")
    L.append(biz.get("name", ""))
    if biz.get("phone"):
        L.append(biz["phone"])
    return "\n".join(L).strip()


def render_text(spec, c):
    client = spec.get("client", {})
    biz = spec.get("business", {})
    first = (client.get("name", "there").split() or ["there"])[0]
    dep = f" Deposit to book is {money(c['deposit'])}." if c["deposit"] else ""
    return (
        f"Hi {first}, it's {biz.get('name', '')}. Sent your estimate over by email — "
        f"total is {money(c['total'])}.{dep} Let me know if you'd like to book it "
        f"or have any questions. Thanks!"
    )


def main():
    ap = argparse.ArgumentParser(description="Instant Quote — estimate engine.")
    ap.add_argument("spec", help="job spec JSON file")
    ap.add_argument("--export", metavar="DIR",
                    help="write estimate.md / email.txt / text.txt to DIR")
    args = ap.parse_args()

    try:
        with open(args.spec, encoding="utf-8") as f:
            spec = json.load(f)
    except FileNotFoundError:
        sys.exit(f"error: can't find {args.spec}")
    except json.JSONDecodeError as e:
        sys.exit(f"error: {args.spec} isn't valid JSON — {e}")

    if not spec.get("line_items"):
        sys.exit("error: no line_items in the spec — nothing to price.")

    c = compute(spec)
    estimate = render_estimate(spec, c)
    email = render_email(spec, c)
    text = render_text(spec, c)

    if args.export:
        import os
        os.makedirs(args.export, exist_ok=True)
        for name, body in (("estimate.md", estimate), ("email.txt", email), ("text.txt", text)):
            with open(os.path.join(args.export, name), "w", encoding="utf-8") as f:
                f.write(body + "\n")
        print(f"Wrote estimate.md, email.txt, text.txt to {args.export}/")
        print(f"Total: {money(c['total'])}  |  Deposit: {money(c['deposit'])}")
    else:
        print(estimate)
        print("\n\n" + "=" * 60 + "\nCLIENT EMAIL\n" + "=" * 60 + "\n")
        print(email)
        print("\n\n" + "=" * 60 + "\nCLIENT TEXT\n" + "=" * 60 + "\n")
        print(text)


if __name__ == "__main__":
    main()
