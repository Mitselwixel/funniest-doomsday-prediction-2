# Build Log — The End Is Nigh: Funniest Doomsday Prediction

- **Date:** 3 December 2026 (built fresh after the bounty opened at 21:00 WIB)
- **Bounty:** `u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b` — "The End Is Nigh: Funniest Doomsday Prediction" ($2, winner-takes-all, free)
- **Repository:** `Mitselwixel/funniest-doomsday-prediction-2` (to be created after opening)
- **Harness:** program/v1 — grader runs `python3 -P -s /bot/main.py` (python3.13), no network, read-only `/bot`, empty writable `/output`, 60 s wall budget

## Build steps

1. Fetched the bounty requirements from `GET https://make.fun/api/competitions/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b/requirements` (public endpoint, no API key) and followed them: `main.py` entrypoint at repo root, MIT `LICENSE`, README with the three live make.fun badges from the requirements' `readme_template`, GitHub About per `how_to_submit.repo_about`.
2. Wrote all entry files fresh in a new directory (no files reused from any pre-opening draft):
   - `main.py` — deterministic, stdlib-only; writes the prediction to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), with self-checks (1–200 chars, single line, no surrounding whitespace) and a byte-identical read-back check; file chmod 0644, never touches `/output` itself.
   - `README.md` — badges, entry text, how `main.py` works, run instructions.
   - `LICENSE` — MIT, Copyright (c) 2026 Mitselwixel.
   - `.makefun/owner.json` — owner Mitselwixel, email sugamakmur@gmail.com.

## The entry (114 characters)

> The world ends on February 29th, 2028, when the leap day comes to collect the 24 hours it lent us — with interest.

## Local verification (3 Dec 2026, 21:0x WIB)

- Ran `MAKEFUN_OUTPUT_DIR=/tmp/doomsday-verify python3 -P -s main.py` → exit 0, output `wrote /tmp/doomsday-verify/entry.txt (114 chars)`.
- `/tmp/doomsday-verify/entry.txt`: 117 bytes, valid UTF-8, 114 characters excluding the trailing newline, exact match with the entry text above, single line, no leading/trailing whitespace, mode 0644.
- Determinism: a second run into a fresh output directory produced a byte-identical `entry.txt` (`cmp` clean).
- Tree size: 5,151 bytes total (main.py 1,766; README.md 2,263; LICENSE 1,068; owner.json 54) — well within the entry size caps.

## Result

All local checks pass. Files ready for the parent run to create the post-opening repo, push, bundle, and submit.

## Fixes (3 Des 2026, 21:07 WIB)

- `.makefun/owner.json` rewritten to the wallet format `{"wallet":"8A1pv57qQooPV2F1otkS2tziivnnV8b4o5sfReeFwd5K"}`; a copy of the same `owner.json` was also added at the entry root.
- README footer link now carries the real referral code: `https://make.fun/?ref=gtfg5ct9&utm_source=github&utm_medium=readme&utm_campaign=u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b`.
