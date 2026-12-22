"""Conservative paper-trading bot for predicted.gg crypto race.

Strategy: diversified moderate exposure (BTC/ETH/SOL), staged entries,
low churn. MPPM(gamma=10) punishes variance, so position sizes stay
small relative to the $100k paper equity and entries are spread out.
API key comes from the environment only; never commit it.
"""
import json, os, sys, time, urllib.request

API = os.environ.get("PREDICTED_API_URL", "https://api.predicted.gg")
KEY = os.environ["CT_API_KEY"]
COMMIT8 = os.environ["RACE_COMMIT8"].lower()

# symbol -> target notional USD (paper). Total ~18% of equity.
TARGETS = {"BTC-USD": 9000.0, "ETH-USD": 5000.0, "SOL-USD": 4000.0}
TRANCHES = 4  # split each target into staged entries -> >=12 fills


def call(path, payload=None):
    req = urllib.request.Request(
        API + path,
        data=None if payload is None else json.dumps(payload).encode(),
        method="GET" if payload is None else "POST",
        headers={"Authorization": f"Bearer {KEY}", "Content-Type": "application/json",
                 "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode())


def main() -> int:
    acct = call("/v1/account")
    print("equity", acct.get("equity"), "cash", acct.get("cash"))
    n = int(os.environ.get("START_N", "1"))
    for tranche in range(TRANCHES):
        for symbol, target in TARGETS.items():
            notional = target / TRANCHES
            order = {
                "client_order_id": f"mf1.{COMMIT8}.{n}",
                "symbol": symbol,
                "asset_class": "crypto",
                "side": "buy",
                "type": "market",
                "notional": f"{notional:.2f}",
                "time_in_force": "gtc",
            }
            res = call("/v1/orders", order)
            o = res.get("order", {})
            print(order["client_order_id"], symbol, notional,
                  o.get("status"), "filled", o.get("filled_qty"),
                  "fees", o.get("fees"))
            n += 1
            time.sleep(2)
        if tranche < TRANCHES - 1:
            time.sleep(int(os.environ.get("TRANCHE_GAP_SEC", "60")))
    acct = call("/v1/account")
    print("final equity", acct.get("equity"), "fees_total", acct.get("fees_total"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
