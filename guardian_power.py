"""Guardian Power entrypoint router: Public Site (/) and Private Melt Partner Portal (/partners-melt)."""
from __future__ import annotations

import streamlit as st

st.set_page_config(
    page_title="Guardian Power | Decentralized Direct-DC Energy",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

public_page = st.Page("public_site.py", title="Guardian Power", icon="⚡", default=True)
melt_page = st.Page(
    "partners_melt.py",
    title="Guardian Power × The Melt Partner Portal",
    icon="🔒",
    url_path="partners-melt",
)

# Support ?partner=melt on root URL as a convenient alias to /partners-melt
if st.query_params.get("partner", "").lower() == "melt":
    st.switch_page(melt_page)

pg = st.navigation([public_page, melt_page], position="hidden")
pg.run()
