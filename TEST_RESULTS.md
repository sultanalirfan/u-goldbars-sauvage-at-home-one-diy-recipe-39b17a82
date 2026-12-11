# Test results — Sauvage at Home: One DIY Recipe

Run locally 11 Dec 2026 (WIB), before submit. All commands run from the
repository root unless noted.

## 1. Program run (default output dir)

```
$ MAKEFUN_OUTPUT_DIR=/tmp/out-test python3 main.py
wrote /tmp/out-test/entry.txt (980 chars, 986 bytes)
```

## 2. Gate self-check (mirrors the sealed scorer)

- `entry.txt` is UTF-8, 980 characters (gate: 1–1000), 986 bytes,
  not whitespace-only → PASS.
- Formula arithmetic verified: concentrate weights
  0.86 + 0.27 + 1.08 + 0.38 + 0.11 + 2.70 = 5.40 g;
  shares 16 + 5 + 20 + 7 + 2 + 50 = 100%;
  dilution 5.40 / 30.00 = 18% w/w; alcohol 10.00 + 14.60 = 24.60 g.

## 3. Sandbox simulation (exact grader invocation)

Repo copied to `/bot` (read-only), run as user `nobody` (uid 65534)
from `/` with `python3 -P -s /bot/main.py`:

```
wrote /output/entry.txt (980 chars, 986 bytes)
exit=0
```

Second run produced a byte-identical `entry.txt` → deterministic. PASS.

## 4. Internal judge (SolAPI gpt-6.1-sol, Mode MAX)

Recipe judged against the bounty brief's 5 criteria vs a strong
15% EDP / 10.00 g / 6-note / 14+7-day rival:

| Round | Score | Change applied |
|-------|-------|----------------|
| 1 | 78/100 | 18% w/w basis, FCF bergamot, material forms |
| 2 | 84/100 | dropped extra notes, rebalanced to 6 notes |
| 3 | 84/100 | ambroxan 12% → 16%, vanilla 7% → 5%, anise 5% → 2%, dissolve in 10.00 g alcohol, 7-day post-dilution rest |

Rounds 2–3 plateaued at 84/100, so the highest score stands
(SPECS Prinsip 5). The recipe text in `main.py` was written by the
agent in-session; SolAPI output was used only as critique, never
pasted raw.

## 5. Kit check

```
$ node cli/makefun.mjs check --kit <kit> --repo repo
4 passed, 1 failed, 15 skipped, 5 checked at submission
```

Passed: `competition_open`, `snapshot` (5 files, 8,810 bytes),
`license_osi` (SPDX MIT), `entrypoint` (main.py → python3.13).
Failed: `transcripts_present` only — fixed by bundling the build
sessions before submit (see `SUBMIT-READY.md` in the work dir).
Skipped checks are transcript checks (no bundle yet at check time)
and at-submission checks (repo public / owner / created-after-open /
commit pushed — handled by the parent when creating the GitHub repo).

## 6. Secret scan

```
$ grep -rniE "api-key|secret|token|password|private" .
(no matches)
```

Clean. No key or token is stored in the repository.
