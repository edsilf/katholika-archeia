# Koren Research Files (Strictly Separate from UXLC)

This folder is reserved for optional offline copies of the five McKay Koren Torah research files from Australian National University (ANU):

- `genesis.koren` (78,064 letters)
- `exodus.koren` (63,529 letters)
- `leviticus.koren` (44,790 letters)
- `numbers.koren` (63,530 letters)
- `deuteronomy.koren` (54,892 letters)

**No third-party Koren text is bundled in this repository.**

## Why Separate from UXLC?
- **Koren** (`data/koren-research/`) is used for replicating published Torah-code (ELS) studies (304,805 letters across 5,847 verses; SHA-256 of concatenated 22-symbol stream: `5f375dc60f36a31155a25ca345aeb9900eb17c7be414c9858bda5ff12bf4bf1d`).
- **UXLC 2.6** (`01-biblical/saved/hebrew-uxlc/`) is used for Hebrew textual study and cross-edition comparison. Letter counts and orthography can differ between editions; never mix the two streams.

## Online Retrieval (No Download Needed)
```sh
python3 tools/Koren-Torah-Check.py
python3 tools/Koren-Torah-Check.py --book genesis --term תורה --step 50
python3 tools/Koren-Torah-Check.py --term "יצחק רבין" --step 4772
```

## Offline Download Commands
```sh
for b in genesis exodus leviticus numbers deuteronomy; do
  curl -fsSL "https://users.cecs.anu.edu.au/~bdm/dilugim/data/${b}.koren" -o "data/koren-research/${b}.koren"
done
python3 tools/Koren-Torah-Check.py --folder data/koren-research
python3 tools/ka_els.py --edition koren --koren-folder data/koren-research --book genesis --term "תורה" --step-min 50 --step-max 50 --grid
```
