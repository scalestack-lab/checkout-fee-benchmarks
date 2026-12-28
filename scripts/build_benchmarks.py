import csv
import json
import os
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from portus_checkout_fees.calc import UPDATED_DATE, compare_fees  # noqa: E402

DATA_DIR = ROOT / "data"
DATA_DIR.mkdir(exist_ok=True)

GMV_LADDER = [5000, 10000, 15000, 25000, 50000, 100000]
STACKS = ["gumroad", "lemonsqueezy", "stripe_rewardful", "patreon"]


def build_rows() -> list[dict]:
    rows = []
    for stack in STACKS:
        for gmv in GMV_LADDER:
            rows.append(compare_fees(stack=stack, monthly_gmv=gmv, avg_order_value=50.0))
    return rows


def render_table(rows: list[dict], stack: str) -> str:
    subset = [r for r in rows if r["stack"] == stack]
    lines = [
        "| Monthly GMV | Comp Fee/Mo | Comp % | Whop Fee/Mo | Whop % | Tax +2% On? | Est. Diff/Mo | Est. Diff/Yr |",
        "| ---: | ---: | ---: | ---: | ---: | :---: | ---: | ---: |",
    ]
    for r in subset:
        tax_flag = "Yes" if r["tax_remit_2pct"] else "No"
        lines.append(
            f"| ${r['monthly_gmv_usd']:,.0f} | ${r['competitor_monthly_usd']:,.0f} | {r['competitor_effective_pct']:.2f}% | "
            f"${r['whop_modeled_monthly_usd']:,.0f} | {r['whop_effective_pct']:.2f}% | {tax_flag} | "
            f"${r['monthly_savings_usd']:,.0f} | ${r['annual_savings_usd']:,.0f} |"
        )
    return "\n".join(lines)


def write_readme(rows: list[dict]) -> str:
    md = f"""# Checkout Fee Benchmarks (Updated {UPDATED_DATE})

Open JSON/CSV dataset and zero-dependency Python CLI comparing **Whop** (Dec 2026 modular rates: `2.7% + $0.30` domestic base) against **Gumroad Direct** (including the automatic drop from `10%` to `5%` past `$20K/mo`), **Lemon Squeezy**, **Stripe + Rewardful Starter**, and **Patreon** at `$50` AOV.

- **Interactive Calculator:** [https://pay.portus.co.za/](https://pay.portus.co.za/?utm_source=github&utm_medium=repo&utm_campaign=benchmarks)
- **Live JSON Schedule:** [https://pay.portus.co.za/fees.json](https://pay.portus.co.za/fees.json)
- **Remote MCP Server (Streamable HTTP, no auth):** `https://pay.portus.co.za/mcp`
- **Python CLI:** `pip install portus-checkout-fees` then `portus-fees --stack gumroad --gmv 25000 --aov 50`

## Gumroad Direct vs. Whop (`+2%` Tax & Remit Included)
{render_table(rows, "gumroad")}

## Lemon Squeezy vs. Whop (`+2%` Tax & Remit Included)
{render_table(rows, "lemonsqueezy")}

## Stripe + Rewardful Starter (`$49/mo`) vs. Whop Domestic Base
{render_table(rows, "stripe_rewardful")}

## Patreon (`10%`) vs. Whop Domestic Base
{render_table(rows, "patreon")}

## Key Pricing & Tax Scope Notes
- **Whop history:** 30% marketplace cut removed May 2025; flat 3% platform fee removed August 2026.
- **Optional Whop add-ons (not toggled above unless noted):** `+0.5%` billing, `+0.8%` orchestration, `+1.5%` international cards, `+1.0%` FX conversion, `$0.03` 3DS + `$0.07` Radar (`$0.10/txn`), `1.25%` affiliate-attributed sales (`$0` fixed monthly).
- **MoR distinction:** Per Whop Seller Terms (updated July 14, 2026), Whop acts as MoR for card rules and settlement only; the seller remains supplier for tax. Gumroad and Lemon Squeezy act as full tax MoR. Verify live vendor pricing before migrating.

## Machine-Readable Files
- `data/benchmarks.json` — full matrix
- `data/benchmarks.csv` — spreadsheet-ready table

## Partner Disclosure
Test link: [https://pay.portus.co.za/go/whop?utm_source=github](https://pay.portus.co.za/go/whop?utm_source=github) — if you onboard and process on Whop through this partner link, Portus Ops may earn a fee share from Whop at zero extra cost to you.
"""
    (ROOT / "README.md").write_text(md, encoding="utf-8")
    return md


def sync_gist(md: str, csv_text: str) -> None:
    token = os.environ.get("GIST_TOKEN", "").strip()
    gist_id = os.environ.get("GIST_ID", "").strip()
    if not token or not gist_id:
        print("INFO: GIST_TOKEN or GIST_ID not set — skipping Gist sync.")
        return
    payload = json.dumps({
        "description": f"Digital Checkout Fee Benchmarks ({UPDATED_DATE}) — pay.portus.co.za",
        "files": {
            "README.md": {"content": md},
            "benchmarks.csv": {"content": csv_text},
        },
    }).encode("utf-8")
    req = urllib.request.Request(
        f"https://api.github.com/gists/{gist_id}",
        data=payload,
        method="PATCH",
        headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
            "User-Agent": "PortusBenchmarks/1.0",
            "Content-Type": "application/json",
        },
    )
    with urllib.request.urlopen(req, timeout=20) as r:
        print(f"Gist updated: HTTP {r.status}")


def main() -> None:
    rows = build_rows()
    (DATA_DIR / "benchmarks.json").write_text(json.dumps(rows, indent=2), encoding="utf-8")

    csv_path = DATA_DIR / "benchmarks.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    md = write_readme(rows)
    sync_gist(md, csv_path.read_text(encoding="utf-8"))
    print(f"Generated {len(rows)} benchmark rows.")


if __name__ == "__main__":
    main()
