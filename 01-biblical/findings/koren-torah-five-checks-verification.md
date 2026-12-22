# Finding: Koren Torah Five-Check Live Verification (2026-12-22 MST)

Return to [[01-biblical/README]] | [[HOME]] | [[data/koren-research/README]].

## Execution Record
- **Date:** Tuesday, Dec 22, 2026 (MST)
- **Command:** `python3 tools/Koren-Torah-Check.py`
- **Source:** Live retrieval of the five ANU McKay `.koren` files (`https://users.cecs.anu.edu.au/~bdm/dilugim/data/`) into memory (no third-party text bundled).
- **Stream Verification:** 304,805 letters across 5,847 verses; SHA-256 matched `5f375dc60f36a31155a25ca345aeb9900eb17c7be414c9858bda5ff12bf4bf1d`.

## Verified Results (5 / 5 PASS)
| # | Scope | Term | Start (1-based) | Step | Result | Verse Positions |
|---|---|---|---:|---:|---|---|
| 1 | Genesis | תורה | 6 | +50 | **PASS** | 6 (Gen 1:1), 56 (Gen 1:2), 106 (Gen 1:4), 156 (Gen 1:5) |
| 2 | Exodus | תורה | 8 | +50 | **PASS** | 78072 (Exod 1:1), 78122 (Exod 1:2), 78172 (Exod 1:5), 78222 (Exod 1:6) |
| 3 | Leviticus | יהוה | 2 | +8 | **PASS** | 141595, 141603, 141611, 141619 (all Lev 1:1) |
| 4 | Combined Torah | יצחק רבין | 254,246 | +4,772 | **PASS** | Deut 2:33, 4:42, 7:20, 11:1, 13:11, 17:5, 21:5, 24:16 |
| 5 | Combined Torah | רוצח אשר ירצח | 259,009 | +1 | **PASS** | 259,009–259,019 (all Deut 4:42) |

- **Verified intersection:** Sequences 4 and 5 cross at Torah letter **259,018** in **Deuteronomy 4:42**.
- **Scope of claim (Rule 24):** These checks verify only that these exact letters occur at these positions in the ANU McKay Koren stream. They do not establish prediction, intentional encoding, or statistical significance.
