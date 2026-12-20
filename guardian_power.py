"""Guardian Power public site entrypoint."""
from __future__ import annotations

import streamlit as st

st.set_page_config(
    page_title="Guardian Power | Decentralized Direct-DC Energy",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

public_page = st.Page("public_site.py", title="Guardian Power", icon="⚡", default=True)
st.navigation([public_page], position="hidden").run()
