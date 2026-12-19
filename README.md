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
- **Partner Portal Route:** `guardian-power.streamlit.app/partners-melt` (or `?partner=melt`), **fail-closed** until `MELT_PORTAL_CODE_SHA256` (preferred 64-char hex SHA-256 digest) or `MELT_PORTAL_CODE` is set in **Settings → Secrets** or environment variables. Marked `noindex, nofollow`, zero hardcoded fallback passcode, zero URL query-param credentials, 5-attempt lockout cooldown, and Mutual NDA acknowledgement step.
- **Security Note:** This repository is **public**. Do **not** store secrets, raw CAD, BOM, or unpublished IP specifications in source code. For confidential disclosures, host the partner portal from a private repo or send PDFs only after a signed Mutual NDA.
- **Optional Secrets (`Settings → Secrets`):** `GITHUB_TOKEN`, `MELT_PORTAL_CODE_SHA256` (or `MELT_PORTAL_CODE`)
