# ⚡ Guardian Power

Decentralized Direct-DC Energy, Zero-Water Green Data Centre Microgrids & Technical Partnership Portal (Central Coast / Hunter, NSW).

## Local Run
```powershell
pip install -r requirements.txt
streamlit run guardian_power.py
```

## Streamlit Cloud Deployment
- **Repository:** `g3ffr0-netizen/guardian-power`
- **Branch:** `main`
- **Main file path:** `guardian_power.py`
- **Recommended App URL:** `guardian-power.streamlit.app`
- **Private Melt Partner Portal Route:** `guardian-power.streamlit.app/partners-melt` (or `?partner=melt`), gated by `MELT_PORTAL_CODE` (default `MELT2027`, configurable in `Settings → Secrets` or env var) and marked `noindex, nofollow`.
- **Optional Secrets (`Settings → Secrets`):** `GITHUB_TOKEN`, `MELT_PORTAL_CODE`