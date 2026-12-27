# KNOWN-GOOD — Ginger / Kate Fetch Mode (2026-12-27)

**Status: WORKING — VERIFIED LIVE.** Do NOT delete or overwrite this folder or these files.

- **What it is:** the Fetch Mode pages for buddyfetch.ai ("Hey Ginger! Let's Roll."), routes:
  - `/` + `/heyginger` + `/HeyGinger` → `index.html`
  - `/ginger` → `ginger.html`
  - `/gingerv3` + `/gingerv2` + `/ginger-v2` + `/HeyGingerV2` + `/GingerV3` → `gingerv3.html`
  - (all three files are byte-identical)
- **Design/content:** the exact **OCT 13** Ginger card (base commit `ae016e4`).
- **On top of Oct 13, only robustness was added** (no design/content change):
  1. Mic non-fatal — avatar always starts; "Tap to Talk" button if the mic is blocked.
  2. Auto-reconnect on disconnect (up to 3×) instead of bouncing to the home card.
  3. Only Kate's audio played (skip other visitors).
  4. `?mode=fetch` (also `live|call`) deep-link auto-start (for the ABL live-chat launcher).
  5. End Call is intentional — returns to the card, no auto-reconnect.

## Provenance
- Live commit: `c4c1b3f` (after `624eda3`) on GitHub `buddygoodwon-ops/buddyfetch-web` `main`.
- SHA256 (each file, all identical): `661BF7EB7D06CE18CFD60136705C6EE8D618526CD63DDD806AE8769E5EE4DE4A`
- Verified working live 2026-12-27 ~00:35 PT: avatar video playing (756×1220), status "Connected — Kate TruLove (AmericasBestLenders.com) is on.", bridge `vapi_open:true`, VAPI `assistant.started`.

## Runtime dependency (unchanged)
Fetch Mode runs through the **local laptop bridge** — room `gingerv3-demo`, port `8772`, VAPI assistant `3385f12c-bda1-45c9-a371-40980e70e4e7`, LemonSlice avatar `agent_150ea2643ffc45a6`.

## Rule
Keep ONE always-working version. Archive allowed. **Never delete or overwrite** the known-good copy. New versions must be saved as SEPARATE files.
