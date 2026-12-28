"""Deterministic Dec 2026 digital-checkout fee calculator (stdlib only)."""

from typing import Dict, Optional

CALCULATOR_URL = "https://pay.portus.co.za/"
MCP_URL = "https://pay.portus.co.za/mcp"
PARTNER_URL = "https://pay.portus.co.za/go/whop?utm_source=pypi&utm_medium=pkg"
UPDATED_DATE = "2026-12-28"

STACK_LABELS: Dict[str, str] = {
    "gumroad": "Gumroad Direct (Full Tax MoR)",
    "lemonsqueezy": "Lemon Squeezy (Full Tax MoR)",
    "stripe_rewardful": "Stripe + Rewardful Starter",
    "patreon": "Patreon (10% Platform)",
}


def compare_fees(
    stack: str,
    monthly_gmv: float,
    avg_order_value: float = 50.0,
    include_tax_remit: Optional[bool] = None,
    include_billing: bool = False,
    include_orchestration: bool = False,
    include_international: bool = False,
    include_fx: bool = False,
    include_fraud_screening: bool = False,
) -> dict:
    """Return monthly, quarterly, and annual fee comparisons in USD."""
    if stack not in STACK_LABELS:
        raise ValueError(f"Unsupported stack '{stack}'. Choose from: {list(STACK_LABELS)}")
    gmv = max(1.0, float(monthly_gmv))
    aov = max(1.0, float(avg_order_value))
    txns = gmv / aov

    tax_on = (
        (stack in ("gumroad", "lemonsqueezy"))
        if include_tax_remit is None
        else bool(include_tax_remit)
    )

    if stack == "gumroad":
        comp = (
            min(gmv, 20000.0) * 0.10
            + max(gmv - 20000.0, 0.0) * 0.05
            + txns * 0.50
            + gmv * 0.029
            + txns * 0.30
        )
    elif stack == "lemonsqueezy":
        comp = gmv * 0.05 + txns * 0.50 + (gmv * 0.015 if include_international else 0.0)
    elif stack == "stripe_rewardful":
        comp = (
            gmv * 0.029
            + txns * 0.30
            + 49.0
            + (gmv * 0.015 if include_international else 0.0)
            + (gmv * 0.010 if include_fx else 0.0)
        )
    else:
        comp = gmv * 0.10 + gmv * 0.029 + txns * 0.30

    whop_base = gmv * 0.027 + txns * 0.30
    whop = (
        whop_base
        + (gmv * 0.005 if include_billing else 0.0)
        + (gmv * 0.008 if include_orchestration else 0.0)
        + (gmv * 0.020 if tax_on else 0.0)
        + (gmv * 0.015 if include_international else 0.0)
        + (gmv * 0.010 if include_fx else 0.0)
        + (txns * 0.10 if include_fraud_screening else 0.0)
    )

    savings_mo = comp - whop
    return {
        "updated": UPDATED_DATE,
        "stack": stack,
        "stack_label": STACK_LABELS[stack],
        "monthly_gmv_usd": round(gmv, 2),
        "avg_order_value_usd": round(aov, 2),
        "est_transactions": round(txns),
        "tax_remit_2pct": tax_on,
        "competitor_monthly_usd": round(comp, 2),
        "competitor_effective_pct": round((comp / gmv) * 100.0, 2),
        "whop_base_monthly_usd": round(whop_base, 2),
        "whop_modeled_monthly_usd": round(whop, 2),
        "whop_effective_pct": round((whop / gmv) * 100.0, 2),
        "monthly_savings_usd": round(savings_mo, 2),
        "quarterly_savings_usd": round(savings_mo * 3.0, 2),
        "annual_savings_usd": round(savings_mo * 12.0, 2),
        "calculator_url": f"{CALCULATOR_URL}?stack={stack}&gmv={int(gmv)}&aov={int(aov)}",
        "partner_url": PARTNER_URL,
    }
