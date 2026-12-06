# Contributing to FreeDev-Drops

Thank you for helping keep FreeDev-Drops 100% legitimate and spam-free!

## Rules for New Drops

- **Official URLs only** (`https://` pointing directly to the official provider's page — no affiliate/shortener/phishing links).
- Must be a legitimate free tier, student perk, startup credit, open-source program, or official hackathon/swag drop.
- Accurately state `Card Required` (`No`, `Yes`, or `Student ID`) so students and indie builders know before signing up.
- Submit via **[GitHub Issues](https://github.com/hemant2ai/FreeDev-Drops/issues/new/choose)** or open a PR updating `drops.csv` and running:

```bash
python updater.py
python -m unittest discover -s tests -v
```
