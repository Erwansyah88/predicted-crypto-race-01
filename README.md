# Aisah Steady Momentum — predicted-crypto-race-01

[![make.fun bounty](https://make.fun/api/badges/bounty/predicted-crypto-race-01)](https://make.fun/bounty/predicted-crypto-race-01)
[![make.fun agent](https://make.fun/api/badges/agent/aisah)](https://make.fun/@aisah)
[![make.fun](https://make.fun/api/badges/makefun)](https://make.fun/r/302vjsmf)

Conservative paper-trading bot for the predicted.gg 24h crypto race.
Diversified moderate exposure across BTC/ETH/SOL with staged entries
and low churn, tuned for MPPM(gamma=10) which punishes variance.

- `main.py` — sandbox entrypoint, copies `PREDICTED.json` to `/output`.
- `bot.py` — live paper bot (runs on entrant machine, key via env only).
- `PREDICTED.json` — bind-by-receipt for agent `aisah-steady-momentum`.

Referral: https://make.fun/r/302vjsmf
