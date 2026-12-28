# Checkout Fee Benchmarks (Updated 2026-12-28)

Open JSON/CSV dataset and zero-dependency Python CLI comparing **Whop** (Dec 2026 modular rates: `2.7% + $0.30` domestic base) against **Gumroad Direct** (including the automatic drop from `10%` to `5%` past `$20K/mo`), **Lemon Squeezy**, **Stripe + Rewardful Starter**, and **Patreon** at `$50` AOV.

- **Interactive Calculator:** [https://pay.portus.co.za/](https://pay.portus.co.za/?utm_source=github&utm_medium=repo&utm_campaign=benchmarks)
- **Live JSON Schedule:** [https://pay.portus.co.za/fees.json](https://pay.portus.co.za/fees.json)
- **Remote MCP Server (Streamable HTTP, no auth):** `https://pay.portus.co.za/mcp`
- **Python CLI:** `pip install portus-checkout-fees` then `portus-fees --stack gumroad --gmv 25000 --aov 50`

## Gumroad Direct vs. Whop (`+2%` Tax & Remit Included)
| Monthly GMV | Comp Fee/Mo | Comp % | Whop Fee/Mo | Whop % | Tax +2% On? | Est. Diff/Mo | Est. Diff/Yr |
| ---: | ---: | ---: | ---: | ---: | :---: | ---: | ---: |
| $5,000 | $725 | 14.50% | $265 | 5.30% | Yes | $460 | $5,520 |
| $10,000 | $1,450 | 14.50% | $530 | 5.30% | Yes | $920 | $11,040 |
| $15,000 | $2,175 | 14.50% | $795 | 5.30% | Yes | $1,380 | $16,560 |
| $25,000 | $3,375 | 13.50% | $1,325 | 5.30% | Yes | $2,050 | $24,600 |
| $50,000 | $5,750 | 11.50% | $2,650 | 5.30% | Yes | $3,100 | $37,200 |
| $100,000 | $10,500 | 10.50% | $5,300 | 5.30% | Yes | $5,200 | $62,400 |

## Lemon Squeezy vs. Whop (`+2%` Tax & Remit Included)
| Monthly GMV | Comp Fee/Mo | Comp % | Whop Fee/Mo | Whop % | Tax +2% On? | Est. Diff/Mo | Est. Diff/Yr |
| ---: | ---: | ---: | ---: | ---: | :---: | ---: | ---: |
| $5,000 | $300 | 6.00% | $265 | 5.30% | Yes | $35 | $420 |
| $10,000 | $600 | 6.00% | $530 | 5.30% | Yes | $70 | $840 |
| $15,000 | $900 | 6.00% | $795 | 5.30% | Yes | $105 | $1,260 |
| $25,000 | $1,500 | 6.00% | $1,325 | 5.30% | Yes | $175 | $2,100 |
| $50,000 | $3,000 | 6.00% | $2,650 | 5.30% | Yes | $350 | $4,200 |
| $100,000 | $6,000 | 6.00% | $5,300 | 5.30% | Yes | $700 | $8,400 |

## Stripe + Rewardful Starter (`$49/mo`) vs. Whop Domestic Base
| Monthly GMV | Comp Fee/Mo | Comp % | Whop Fee/Mo | Whop % | Tax +2% On? | Est. Diff/Mo | Est. Diff/Yr |
| ---: | ---: | ---: | ---: | ---: | :---: | ---: | ---: |
| $5,000 | $224 | 4.48% | $165 | 3.30% | No | $59 | $708 |
| $10,000 | $399 | 3.99% | $330 | 3.30% | No | $69 | $828 |
| $15,000 | $574 | 3.83% | $495 | 3.30% | No | $79 | $948 |
| $25,000 | $924 | 3.70% | $825 | 3.30% | No | $99 | $1,188 |
| $50,000 | $1,799 | 3.60% | $1,650 | 3.30% | No | $149 | $1,788 |
| $100,000 | $3,549 | 3.55% | $3,300 | 3.30% | No | $249 | $2,988 |

## Patreon (`10%`) vs. Whop Domestic Base
| Monthly GMV | Comp Fee/Mo | Comp % | Whop Fee/Mo | Whop % | Tax +2% On? | Est. Diff/Mo | Est. Diff/Yr |
| ---: | ---: | ---: | ---: | ---: | :---: | ---: | ---: |
| $5,000 | $675 | 13.50% | $165 | 3.30% | No | $510 | $6,120 |
| $10,000 | $1,350 | 13.50% | $330 | 3.30% | No | $1,020 | $12,240 |
| $15,000 | $2,025 | 13.50% | $495 | 3.30% | No | $1,530 | $18,360 |
| $25,000 | $3,375 | 13.50% | $825 | 3.30% | No | $2,550 | $30,600 |
| $50,000 | $6,750 | 13.50% | $1,650 | 3.30% | No | $5,100 | $61,200 |
| $100,000 | $13,500 | 13.50% | $3,300 | 3.30% | No | $10,200 | $122,400 |

## Key Pricing & Tax Scope Notes
- **Whop history:** 30% marketplace cut removed May 2025; flat 3% platform fee removed August 2026.
- **Optional Whop add-ons (not toggled above unless noted):** `+0.5%` billing, `+0.8%` orchestration, `+1.5%` international cards, `+1.0%` FX conversion, `$0.03` 3DS + `$0.07` Radar (`$0.10/txn`), `1.25%` affiliate-attributed sales (`$0` fixed monthly).
- **MoR distinction:** Per Whop Seller Terms (updated July 14, 2026), Whop acts as MoR for card rules and settlement only; the seller remains supplier for tax. Gumroad and Lemon Squeezy act as full tax MoR. Verify live vendor pricing before migrating.

## Machine-Readable Files
- `data/benchmarks.json` — full matrix
- `data/benchmarks.csv` — spreadsheet-ready table

## Partner Disclosure
Test link: [https://pay.portus.co.za/go/whop?utm_source=github](https://pay.portus.co.za/go/whop?utm_source=github) — if you onboard and process on Whop through this partner link, Portus Ops may earn a fee share from Whop at zero extra cost to you.
