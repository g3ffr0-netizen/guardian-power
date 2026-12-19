"""Private Partner Portal for The Melt Accelerator & Melt Ventures (/partners-melt).

Security design:
- Fail-closed passcode authentication: requires MELT_PORTAL_CODE_SHA256 (preferred)
  or MELT_PORTAL_CODE in Streamlit Secrets / environment variables. Zero hardcoded fallback.
- Never reads or writes credentials in URL query parameters.
- Constant-time SHA-256 digest comparison via hmac.compare_digest.
- Session brute-force lockout (5 failed attempts -> 5-minute cooldown).
- Explicit Mutual NDA confidentiality acknowledgement step (name, org, email, UTC stamp).
- All user-supplied fields HTML-escaped before rendering in the printable brief.

IMPORTANT: Source code inside a PUBLIC GitHub repo is visible to anyone on GitHub.
Keep unpublished specs, CAD, BOM, and trade-secret recipes out of public repos and
host confidential portals from a private repo or offline PDF after a signed Mutual NDA.
"""
from __future__ import annotations

import hashlib
import hmac
import html
import os
import re
import time
from datetime import datetime, timezone
from typing import Optional

import pandas as pd
import streamlit as st

_MAX_AUTH_ATTEMPTS = 5
_LOCKOUT_SECONDS = 300
_HEX_SHA256_RE = re.compile(r"^[0-9a-fA-F]{64}$")
_EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def _sha256_hex(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def _read_secret_or_env(key: str) -> Optional[str]:
    val: Optional[str] = None
    try:
        raw = st.secrets.get(key, None)
        if raw is not None:
            val = str(raw).strip()
    except Exception:
        val = None
    if not val:
        env_raw = os.getenv(key)
        if env_raw:
            val = env_raw.strip()
    return val or None


def _expected_code_digest() -> Optional[str]:
    """Return expected 64-char SHA-256 hex digest, or None (fail closed) if unconfigured."""
    digest = _read_secret_or_env("MELT_PORTAL_CODE_SHA256")
    if digest and _HEX_SHA256_RE.fullmatch(digest):
        return digest.lower()

    plain = _read_secret_or_env("MELT_PORTAL_CODE")
    if plain:
        return _sha256_hex(plain)

    return None


def _clear_portal_session() -> None:
    for key in (
        "melt_unlocked",
        "melt_nda_accepted",
        "melt_reviewer_name",
        "melt_reviewer_org",
        "melt_reviewer_email",
        "melt_nda_timestamp",
        "melt_code_input",
    ):
        st.session_state.pop(key, None)


def _render_print_brief_html(
    reviewer_name: str,
    reviewer_org: str,
    reviewer_email: str,
    nda_timestamp: str,
) -> str:
    """Return a clean, standalone printable executive brief HTML file with escaped watermark."""
    esc_name = html.escape(reviewer_name)
    esc_org = html.escape(reviewer_org)
    esc_email = html.escape(reviewer_email)
    esc_ts = html.escape(nda_timestamp)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="robots" content="noindex, nofollow">
<title>Guardian Power — Executive Partner Brief (The Melt Accelerator &amp; Melt Ventures)</title>
<style>
  body {{ font-family: system-ui, -apple-system, Segoe UI, sans-serif; color: #0F172A; max-width: 920px; margin: 24px auto; padding: 0 20px; line-height: 1.5; }}
  h1 {{ margin: 0 0 4px 0; font-size: 24px; }}
  h2 {{ margin-top: 20px; font-size: 15.5px; border-bottom: 2px solid #06B6D4; padding-bottom: 4px; color: #0F172A; }}
  .sub {{ color: #475569; font-size: 12.5px; margin-bottom: 14px; }}
  .watermark {{ background: #F1F5F9; border: 1px solid #CBD5E1; border-left: 4px solid #0F172A; padding: 8px 12px; font-size: 12px; margin-bottom: 14px; }}
  .grid {{ display: grid; grid-template-columns: repeat(2, 1fr); gap: 12px; }}
  .card {{ border: 1px solid #CBD5E1; border-radius: 8px; padding: 11px 12px; background: #F8FAFC; font-size: 12.5px; }}
  .badge {{ display: inline-block; background: #0F172A; color: #F8FAFC; font-size: 11px; padding: 2px 8px; border-radius: 999px; font-weight: 700; }}
  table {{ width: 100%; border-collapse: collapse; margin-top: 8px; font-size: 11.5px; }}
  th, td {{ border: 1px solid #CBD5E1; padding: 6px 8px; text-align: left; vertical-align: top; }}
  th {{ background: #E2E8F0; }}
  ul {{ margin: 6px 0 0 18px; padding: 0; }}
  li {{ margin-bottom: 4px; font-size: 12.5px; }}
  @media print {{ .no-print {{ display: none; }} body {{ margin: 0; }} }}
</style>
</head>
<body>
<div class="no-print" style="text-align:right;margin-bottom:12px;">
  <button onclick="window.print()" style="padding:8px 14px;background:#0F172A;color:#fff;border:none;border-radius:6px;cursor:pointer;font-weight:700;">Print / Save as PDF</button>
</div>
<div class="watermark">
  <strong>CONFIDENTIAL SUMMARY — PREPARED FOR:</strong> {esc_name} ({esc_org} · {esc_email}) · Confidentiality acknowledged: {esc_ts}.<br>
  High-level summary only. Full schematics, CAD, BOM, and unpublished specs are provided strictly under a signed Mutual NDA.
</div>
<span class="badge">THE MELT ACCELERATOR &amp; MELT VENTURES · DISCOVERY BRIEF (11 JAN 2027)</span>
<h1>Guardian Power — Phase-1 Direct-DC Loop POC &amp; Modular Portfolio</h1>
<div class="sub">Founder: Geoff Leaudais · Central Coast, NSW · 0448 001 788 · g3ffr0@gmail.com</div>

<h2>1. Phase-1 Lead Build (Recommended 8–12 Week Proof of Concept)</h2>
<ul>
  <li><strong>Core Closed Loop (Off-the-Shelf First):</strong> 5 kW solar (PV/PVT) array + ~40 kWh standard liquid-tempered LFP battery (+15°C to +25°C core target) + heat-pump thermal capture (+ optional series-redundant SiC/contactor trip bench test).</li>
  <li><strong>Measurable POC Outcomes:</strong> Logged daily energy balance (kWh/day), battery core temperature stability, heat-pump COP across real NSW ambient conditions, and fault-trip clearance verification.</li>
  <li><strong>Jan 11 Meeting Ask:</strong> (1) Confirm Phase-1 5 kW loop bench feasibility at Muswellbrook MMC / partner labs, (2) agree on 1–2 concrete 8–12 week test milestones, and (3) execute a Mutual NDA ahead of detailed CAD/BOM exchange.</li>
</ul>

<h2>2. Staged Scale-Up Ladder (Keep Phase 1 Razor-Focused)</h2>
<div class="grid">
  <div class="card"><strong>Phase 2 — Modular Plug-Ins</strong><br>Scale validated loop to 100 kW Direct-DC microgrid &amp; zero-water compute pod (<code>2026908900</code>). Optional coastal composite PVT deck/frame screening (<code>biocomposite-lab</code>) validated with physical coupons before prototyping.</div>
  <div class="card"><strong>Phase 3 — Separate R&amp;D Tracks</strong><br>Twin-Kite AWE &amp; vacuum flywheel (<code>2026909797</code>), high-temp basalt thermal vault, maritime/mining/rail verticals, and MedTech / Exoskeleton / BCI spin-out vault — kept decoupled so they never slow Phase 1.</div>
</div>

<h2>3. Complete 7-of-7 Lodged Australian Provisional Patents (Verified 18 Dec 2026)</h2>
<table>
  <tr><th>Patent No.</th><th>Official IP Australia Lodged Title</th><th>Priority</th><th>12-Mo Deadline</th></tr>
  <tr><td><code>2026908832</code></td><td>Modular Liquid-Cooled Photovoltaic-Thermal (PVT) Canopy System with Interlocking Composite Deck and Variable Tilt Mechanism</td><td>24 Oct 2026</td><td>24 Oct 2027</td></tr>
  <tr><td><code>2026908900</code></td><td>Sovereign Decentralized Direct-DC Compute and Thermal-Storage Infrastructure Architecture</td><td>27 Oct 2026</td><td>27 Oct 2027</td></tr>
  <tr><td><code>2026908973</code></td><td>Hardware-Inhibited Atmospheric Purge Interlock System with Inductive Flyback Suppression for Electrochemical Life-Support Subsystems</td><td>30 Oct 2026</td><td>30 Oct 2027</td></tr>
  <tr><td><code>2026909002</code></td><td>Low-Latency Neural Interface Direct-Coupling Architecture for Motor Restoration (clean title; punctuation typo flagged for conversion)</td><td>31 Oct 2026</td><td>31 Oct 2027</td></tr>
  <tr><td><code>2026909797</code></td><td>Autonomous Twin-Kite Airborne Wind Energy Generation and Counter-Rotating Vacuum Flywheel Storage System with Ducted-Fan Tether Stabilization and Active Airspace/Wildlife Deconfliction</td><td>03 Dec 2026</td><td>03 Dec 2027</td></tr>
  <tr><td><code>2026909980</code></td><td>Isothermal High-Voltage Direct-Current Battery System with Priority Thermal-Survival Load Shedding, Active Direct-DC Cooling, and Decoupled Hardware Safety Interlock</td><td>10 Dec 2026</td><td>10 Dec 2027</td></tr>
  <tr><td><code>2026910183</code></td><td>Direct-DC Superconducting Compute Core and Power Distribution Architecture with Diamond-Anchored Micro-Trace Arrays (wording flagged for attorney review)</td><td>18 Dec 2026</td><td>18 Dec 2027</td></tr>
</table>
<p style="font-size:11.5px;color:#475569;margin-top:8px;"><strong>Note:</strong> Only disclosures contained inside each originally lodged provisional PDF retain the Oct/Dec 2026 priority dates. Attorney review scheduled Aug–Sep 2027 ahead of the Oct–Dec 2027 conversion window. Cyber-Airlock / 40 ft containerized skid scope is under attorney cross-check.</p>

<h2>4. PLE Verification Harness &amp; Proposed Partnership</h2>
<ul>
  <li><strong>PLE Verification Harness (<code>ple_submission</code>):</strong> Plan → Work → Verify execution framework with automated safety gates, bounded retries, and circuit-breaker lockout — paired with separate Python thermal/electrical screening scripts (pre-build checks prior to physical rig validation).</li>
  <li><strong>Partnership Framing:</strong> Clean Australian Pty Ltd structure &amp; IP Assignment Deed discussed post-term-sheet; milestone-vested MMC support equity/warrants negotiable against agreed DFM/test deliverables; R&amp;D Tax Incentive eligibility assessed with registered advisor.</li>
</ul>
</body>
</html>"""


# Inject noindex meta + high-contrast industrial clean-tech theme + print CSS
st.markdown(
    """
    <meta name="robots" content="noindex, nofollow">
    <style>
      .stApp {
        background: #0F172A;
        color: #F8FAFC;
      }
      section[data-testid="stSidebar"] { display: none; }
      header[data-testid="stHeader"] { background: rgba(15, 23, 42, 0.92); }
      .melt-topbar {
        position: sticky;
        top: 0;
        z-index: 99;
        background: rgba(15, 23, 42, 0.96);
        border: 1px solid #1E293B;
        border-bottom: 2px solid #06B6D4;
        border-radius: 12px;
        padding: 12px 18px;
        margin-bottom: 18px;
        display: flex;
        flex-wrap: wrap;
        align-items: center;
        justify-content: space-between;
        gap: 12px;
        backdrop-filter: blur(8px);
      }
      .melt-brand {
        font-size: 15px;
        font-weight: 800;
        color: #F8FAFC;
        letter-spacing: 0.02em;
      }
      .melt-brand span { color: #06B6D4; }
      .melt-nav {
        display: flex;
        flex-wrap: wrap;
        gap: 10px;
        align-items: center;
      }
      .melt-nav a {
        color: #CBD5E1;
        text-decoration: none;
        font-size: 12.5px;
        font-weight: 700;
        padding: 4px 9px;
        border-radius: 6px;
        border: 1px solid #1E293B;
        background: #1E293B;
      }
      .melt-nav a:hover {
        border-color: #06B6D4;
        color: #FFFFFF;
      }
      .melt-hero {
        background: linear-gradient(135deg, #111C33 0%, #0F172A 65%, #0B252C 100%);
        border: 1px solid #1E293B;
        border-left: 5px solid #06B6D4;
        border-radius: 14px;
        padding: 24px 26px;
        margin-bottom: 18px;
      }
      .melt-kicker {
        font-size: 11.5px;
        font-weight: 800;
        letter-spacing: 0.09em;
        text-transform: uppercase;
        color: #10B981;
        margin-bottom: 6px;
      }
      .melt-hero h1 {
        color: #FFFFFF;
        font-size: 1.9rem;
        line-height: 1.2;
        margin: 0 0 10px 0;
      }
      .melt-hero p {
        color: #CBD5E1;
        font-size: 1.0rem;
        line-height: 1.55;
        margin: 0;
      }
      .light-card {
        background: #F8FAFC;
        color: #0F172A;
        border-radius: 12px;
        border: 1px solid #CBD5E1;
        border-top: 4px solid #06B6D4;
        padding: 18px 20px;
        height: 100%;
      }
      .light-card.emerald { border-top-color: #10B981; }
      .light-card.gold { border-top-color: #F59E0B; }
      .light-card h3, .light-card h4 {
        color: #0F172A;
        margin-top: 0;
        margin-bottom: 8px;
      }
      .light-card p, .light-card li {
        color: #334155;
        font-size: 0.94rem;
        line-height: 1.55;
      }
      .ple-band {
        background: linear-gradient(135deg, #064E3B 0%, #0F172A 100%);
        border: 1px solid #10B981;
        border-radius: 14px;
        padding: 20px 24px;
        margin: 14px 0;
      }
      .ple-band h3 { color: #FFFFFF; margin-top: 0; }
      .ple-band p, .ple-band li { color: #E2E8F0; line-height: 1.55; }
      .stage-badge {
        display: inline-block;
        font-size: 11px;
        font-weight: 800;
        padding: 2px 9px;
        border-radius: 999px;
        text-transform: uppercase;
        letter-spacing: 0.04em;
        margin-bottom: 6px;
      }
      .stage-active { background: #10B981; color: #052E16; }
      .stage-next { background: #F59E0B; color: #451A03; }
      .stage-planned { background: #CBD5E1; color: #0F172A; }
      div[data-testid="stMetric"] {
        background: #F8FAFC;
        border: 1px solid #CBD5E1;
        border-top: 3px solid #06B6D4;
        border-radius: 10px;
        padding: 0.85rem 1rem;
      }
      div[data-testid="stMetric"] label,
      div[data-testid="stMetric"] [data-testid="stMetricLabel"] {
        color: #475569 !important;
      }
      div[data-testid="stMetric"] [data-testid="stMetricValue"] {
        color: #0F172A !important;
      }
      @media print {
        .stApp { background: #FFFFFF !important; color: #0F172A !important; }
        .melt-topbar, button, [data-testid="stToolbar"] { display: none !important; }
      }
    </style>
    """,
    unsafe_allow_html=True,
)

# Strip any legacy ?access= query parameter immediately so secrets never linger in URLs
if "access" in st.query_params:
    st.query_params.pop("access", None)

# ---------------------------------------------------------
# STEP 1: FAIL-CLOSED ACCESS CODE GATE (NO URL PARAMS, RATE-LIMITED)
# ---------------------------------------------------------
st.session_state.setdefault("melt_unlocked", False)
st.session_state.setdefault("melt_nda_accepted", False)
st.session_state.setdefault("melt_failed_attempts", 0)
st.session_state.setdefault("melt_lockout_until", 0.0)

expected_digest = _expected_code_digest()

if not st.session_state["melt_unlocked"]:
    _, center, _ = st.columns([1, 1.6, 1])
    with center:
        st.markdown(
            """
            <div class="melt-hero" style="margin-top: 2rem;">
              <div class="melt-kicker">🔒 Private Partner Portal · No-Index</div>
              <h1 style="font-size:1.55rem;">Guardian Power × The Melt Partner Portal</h1>
              <p>Protected summary briefing. Enter your invitation passcode to continue to the confidentiality acknowledgement step.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        if expected_digest is None:
            st.error(
                "Portal access is disabled until `MELT_PORTAL_CODE_SHA256` (recommended) or "
                "`MELT_PORTAL_CODE` is configured in Streamlit Secrets or environment variables.",
                title="Fail-closed lock active",
            )
            st.stop()

        now = time.monotonic()
        lockout_remaining = int(max(0.0, st.session_state["melt_lockout_until"] - now))
        if lockout_remaining > 0:
            st.error(
                f"Too many failed passcode attempts. Please wait **{lockout_remaining} seconds** before retrying.",
                title="Temporary lockout active",
            )
            st.stop()

        with st.form("melt_access_form"):
            entered = st.text_input(
                "Partner access code",
                type="password",
                placeholder="Enter invitation code",
                key="melt_code_input",
            )
            submitted = st.form_submit_button("Continue", type="primary", width="stretch")

        if submitted:
            candidate_digest = _sha256_hex(entered.strip())
            if entered.strip() and hmac.compare_digest(candidate_digest, expected_digest):
                st.session_state["melt_unlocked"] = True
                st.session_state["melt_failed_attempts"] = 0
                st.session_state["melt_lockout_until"] = 0.0
                st.rerun()
            else:
                st.session_state["melt_failed_attempts"] += 1
                remaining = _MAX_AUTH_ATTEMPTS - st.session_state["melt_failed_attempts"]
                if remaining <= 0:
                    st.session_state["melt_lockout_until"] = time.monotonic() + _LOCKOUT_SECONDS
                    st.session_state["melt_failed_attempts"] = 0
                    st.error(
                        "Maximum attempts reached. Portal access locked for 5 minutes.",
                        title="Temporary lockout active",
                    )
                else:
                    st.error(
                        f"Invalid access code. ({remaining} attempt(s) remaining before temporary cooldown.)"
                    )
        st.caption(
            "Credentials are never stored in the URL. Detailed CAD, schematics, BOM, and unpublished recipes "
            "are shared strictly under a signed Mutual NDA."
        )
    st.stop()

# ---------------------------------------------------------
# STEP 2: EXPLICIT MUTUAL NDA CONFIDENTIALITY ACKNOWLEDGEMENT
# ---------------------------------------------------------
if not st.session_state["melt_nda_accepted"]:
    _, center, _ = st.columns([1, 1.8, 1])
    with center:
        st.markdown(
            """
            <div class="melt-hero" style="margin-top: 1.5rem;">
              <div class="melt-kicker">Step 2 of 2 · Confidentiality Acknowledgement</div>
              <h1 style="font-size:1.45rem;">Mutual NDA Notice &amp; Reviewer Check-In</h1>
              <p>This portal contains confidential commercial and IP summary information prepared for invited reviewers only. Do not copy, forward, or distribute without written permission.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.warning(
            "This clickwrap step logs your acknowledgement for the briefing watermark only — "
            "**it does not replace a lawyer-reviewed, executed Mutual NDA PDF.** Full CAD, BOM, schematics, "
            "and unpublished specifications are released only after a signed Mutual NDA.",
            title="Signed Mutual NDA required for full technical disclosures",
        )
        with st.form("melt_nda_form"):
            r_name = st.text_input("Full name", placeholder="e.g. Brett Thomas")
            r_org = st.text_input("Organisation / role", placeholder="e.g. The Melt Accelerator")
            r_email = st.text_input("Work email", placeholder="name@organisation.com.au")
            agreed = st.checkbox(
                "I acknowledge these materials are confidential and must not be redistributed outside agreed Mutual NDA obligations."
            )
            c_enter, c_back = st.columns([1.4, 1.0])
            enter_btn = c_enter.form_submit_button("Acknowledge & open portal", type="primary", width="stretch")
            back_btn = c_back.form_submit_button("Cancel & lock", width="stretch")

        if back_btn:
            _clear_portal_session()
            st.rerun()

        if enter_btn:
            if not r_name.strip() or not r_org.strip():
                st.error("Please enter your full name and organisation.")
            elif not _EMAIL_RE.fullmatch(r_email.strip()):
                st.error("Please enter a valid work email address.")
            elif not agreed:
                st.error("Please tick the confidentiality acknowledgement box to continue.")
            else:
                st.session_state["melt_reviewer_name"] = r_name.strip()
                st.session_state["melt_reviewer_org"] = r_org.strip()
                st.session_state["melt_reviewer_email"] = r_email.strip()
                st.session_state["melt_nda_timestamp"] = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
                st.session_state["melt_nda_accepted"] = True
                st.rerun()
    st.stop()


# ---------------------------------------------------------
# AUTHENTICATED & ACKNOWLEDGED PARTNER PORTAL
# ---------------------------------------------------------
rev_name = st.session_state["melt_reviewer_name"]
rev_org = st.session_state["melt_reviewer_org"]
rev_email = st.session_state["melt_reviewer_email"]
nda_ts = st.session_state["melt_nda_timestamp"]

st.markdown(
    """
    <div class="melt-topbar">
      <div class="melt-brand">⚡ GUARDIAN POWER <span>× THE MELT ACCELERATOR &amp; MELT VENTURES</span></div>
      <div class="melt-nav">
        <a href="#phase-1">Phase-1 Loop POC</a>
        <a href="#roadmap">3-Phase Ladder</a>
        <a href="#patents">7 Provisionals</a>
        <a href="#ple-engine">PLE Harness</a>
        <a href="#partnership">Partnership</a>
        <a href="#due-diligence">Due Diligence</a>
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)

c_act1, c_act2, c_act3 = st.columns([3.2, 1.35, 0.9], vertical_alignment="center")
with c_act1:
    st.caption(
        f"Prepared for **{rev_name}** ({rev_org} · `{rev_email}` · acknowledged `{nda_ts}`) · "
        "Founder: **Geoff Leaudais** (`0448 001 788` · `g3ffr0@gmail.com`)"
    )
with c_act2:
    st.download_button(
        "🖨️ Print / Save PDF Brief",
        data=_render_print_brief_html(rev_name, rev_org, rev_email, nda_ts).encode("utf-8"),
        file_name="Guardian_Power_Melt_Executive_Brief.html",
        mime="text/html",
        width="stretch",
        key="melt_dl_brief",
        help="Downloads a watermarked printable brief (open & press Ctrl+P → Save as PDF).",
    )
with c_act3:
    if st.button("🔒 Lock Portal", width="stretch", key="melt_lock_btn"):
        _clear_portal_session()
        st.rerun()

# ---------------------------------------------------------
# 1. EXECUTIVE HERO & JAN 11 FOCUS
# ---------------------------------------------------------
st.markdown('<div id="phase-1"></div>', unsafe_allow_html=True)
st.markdown(
    """
    <div class="melt-hero">
      <div class="melt-kicker">11 Jan 2027 Discovery Review · Central Coast &amp; Muswellbrook MMC, NSW</div>
      <h1>Phase-1 Proof of Concept: 5 kW Direct-DC Solar-Thermal &amp; Battery Loop</h1>
      <p>Start with an off-the-shelf, fast-to-instrument <strong>5 kW solar (PV/PVT) + ~40 kWh liquid-tempered LFP battery + heat pump</strong> closed loop to gather 8–12 weeks of real measured data — before scaling into 100 kW Direct-DC skids, coastal composite decks, or longer-horizon R&amp;D.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

m1, m2, m3, m4 = st.columns(4)
m1.metric("Phase-1 Array", "5 kW Solar", "PV / PVT closed loop", delta_color="off")
m2.metric("Phase-1 Storage", "~40 kWh LFP", "Standard cells · 15–25 °C target", delta_color="off")
m3.metric("Lodged IP", "7 Provisionals", "IP Australia · verified 18 Dec 2026", delta_color="off")
m4.metric("Conversion Window", "Oct–Dec 2027", "Attorney review Aug–Sep 2027", delta_color="off")

st.info(
    "**Jan 11 Meeting Ask:** (1) Confirm feasibility of building and instrumenting the **Phase-1 5 kW closed-loop bench POC** "
    "at Muswellbrook MMC or partner labs, (2) align on **1–2 measurable 8–12 week test milestones** (daily kWh balance, battery "
    "core temp stability, heat-pump COP, optional SiC/contactor trip test), and (3) execute a **signed Mutual NDA** prior to full CAD/BOM exchange.",
    title="Focused agenda for 11 January 2027",
)

# ---------------------------------------------------------
# 2. STAGED 3-PHASE LADDER
# ---------------------------------------------------------
st.markdown('<div id="roadmap"></div>', unsafe_allow_html=True)
st.markdown("## Staged 3-Phase Roadmap (Keep Phase 1 Tight & Buildable)")

r1, r2, r3 = st.columns(3)
with r1:
    st.markdown(
        """
        <div class="light-card emerald">
          <span class="stage-badge stage-active">Phase 1 · Q1 2027 Lead Build</span>
          <h4>5 kW Core Loop POC</h4>
          <ul>
            <li><strong>Off-the-Shelf Parts:</strong> 5 kW solar/PVT array + ~40 kWh standard LFP battery + heat pump thermal capture loop.</li>
            <li><strong>Measured Proof:</strong> Daily kWh surplus, +15°C to +25°C LFP core temperature stability, real COP logging, and optional series-redundant SiC/contactor fault-trip bench test.</li>
            <li><strong>Goal:</strong> Hard bench data in 8–12 weeks with manageable hardware spend.</li>
          </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )
with r2:
    st.markdown(
        """
        <div class="light-card gold">
          <span class="stage-badge stage-next">Phase 2 · Scale-Up Modules</span>
          <h4>100 kW Skid &amp; Optional Deck</h4>
          <ul>
            <li><strong>100 kW Direct-DC Microgrid Pod:</strong> Scales the proven Phase-1 thermal/DC loop to containerized edge compute (<code>2026908900</code>) and zero-water waste-heat recovery.</li>
            <li><strong>Coastal Composite Screening:</strong> Optional non-conductive composite PVT deck/frame add-on screened via <code>biocomposite-lab</code> — only advanced once physical coupons pass bend, moisture &amp; fire tests.</li>
          </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )
with r3:
    st.markdown(
        """
        <div class="light-card">
          <span class="stage-badge stage-planned">Phase 3 · Separate R&amp;D Tracks</span>
          <h4>Longer-Horizon Verticals</h4>
          <ul>
            <li><strong>Energy &amp; Industry:</strong> Twin-Kite AWE + vacuum flywheel (<code>2026909797</code>), high-temp basalt thermal vault, maritime, mining (60°C+), and rail concepts.</li>
            <li><strong>MedTech / Spin-Out Vault:</strong> Sonny/Roz clinical protocols, exoskeleton safety hardware, and Aether-Link BCI (<code>2026909002</code>) — strictly separate so Phase 1 stays focused.</li>
          </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ---------------------------------------------------------
# 3. COMPLETE 7-OF-7 IP AUSTRALIA PROVISIONAL REGISTER
# ---------------------------------------------------------
st.markdown('<div id="patents"></div>', unsafe_allow_html=True)
st.markdown("## 7 Lodged Australian Provisional Patents (Verified 18 Dec 2026)")
st.caption(
    "Titles and dates synced directly to IP Australia records (`MASTER_PATENT_REGISTER_V2.md`). "
    "Only disclosures inside each originally lodged provisional PDF retain the 2026 priority date."
)

patent_rows = [
    {
        "Patent No.": "2026908832",
        "Official IP Australia Title": "Modular Liquid-Cooled Photovoltaic-Thermal (PVT) Canopy System with Interlocking Composite Deck and Variable Tilt Mechanism",
        "Priority Date": "24 Oct 2026",
        "12-Mo Deadline": "24 Oct 2027",
        "Review Note": "Core Phase-1 PVT/loop anchor",
    },
    {
        "Patent No.": "2026908900",
        "Official IP Australia Title": "Sovereign Decentralized Direct-DC Compute and Thermal-Storage Infrastructure Architecture",
        "Priority Date": "27 Oct 2026",
        "12-Mo Deadline": "27 Oct 2027",
        "Review Note": "Phase-2 100 kW skid / compute pod",
    },
    {
        "Patent No.": "2026908973",
        "Official IP Australia Title": "Hardware-Inhibited Atmospheric Purge Interlock System with Inductive Flyback Suppression for Electrochemical Life-Support Subsystems",
        "Priority Date": "30 Oct 2026",
        "12-Mo Deadline": "30 Oct 2027",
        "Review Note": "Safety interlock subsystem",
    },
    {
        "Patent No.": "2026909002",
        "Official IP Australia Title": "Low-Latency Neural Interface Direct-Coupling Architecture for Motor Restoration",
        "Priority Date": "31 Oct 2026",
        "12-Mo Deadline": "31 Oct 2027",
        "Review Note": "Separate MedTech track; title punctuation typo flagged",
    },
    {
        "Patent No.": "2026909797",
        "Official IP Australia Title": "Autonomous Twin-Kite Airborne Wind Energy Generation and Counter-Rotating Vacuum Flywheel Storage System with Ducted-Fan Tether Stabilization and Active Airspace/Wildlife Deconfliction",
        "Priority Date": "03 Dec 2026",
        "12-Mo Deadline": "03 Dec 2027",
        "Review Note": "Separate Phase-3 AWE track",
    },
    {
        "Patent No.": "2026909980",
        "Official IP Australia Title": "Isothermal High-Voltage Direct-Current Battery System with Priority Thermal-Survival Load Shedding, Active Direct-DC Cooling, and Decoupled Hardware Safety Interlock",
        "Priority Date": "10 Dec 2026",
        "12-Mo Deadline": "10 Dec 2027",
        "Review Note": "Supports isothermal LFP thermal control",
    },
    {
        "Patent No.": "2026910183",
        "Official IP Australia Title": "Direct-DC Superconducting Compute Core and Power Distribution Architecture with Diamond-Anchored Micro-Trace Arrays",
        "Priority Date": "18 Dec 2026",
        "12-Mo Deadline": "18 Dec 2027",
        "Review Note": "Separate compute track; wording flagged for attorney review",
    },
]
st.dataframe(
    pd.DataFrame(patent_rows),
    width="stretch",
    hide_index=True,
    alt="Table listing all seven lodged Australian provisional patents with official titles, priority dates, 12-month conversion deadlines, and review notes.",
)

st.warning(
    "**Scope cross-check in progress (attorney review):** Neither a standalone *Cyber-Airlock* title nor a standalone "
    "*40 ft / 2.5 MWh containerized skid* title sits among the seven lodged titles above. Coverage inside the original "
    "lodged PDFs will be verified with patent attorney **Dr Mason Erkelens** during the **Aug–Sep 2027** review window "
    "ahead of Complete / PCT conversion (4 of 7 deadlines fall within `24–31 Oct 2027`).",
    title="Honest IP scope note",
)

# ---------------------------------------------------------
# 4. PLE EXECUTION & VERIFICATION HARNESS
# ---------------------------------------------------------
st.markdown('<div id="ple-engine"></div>', unsafe_allow_html=True)
st.markdown(
    """
    <div class="ple-band">
      <div class="melt-kicker">Verification &amp; Safety-Gate Discipline</div>
      <h3>⚙️ The PLE Verification Harness (<code>ple_submission</code>)</h3>
      <p><strong>What it actually is:</strong> A deterministic <strong>Plan → Work → Verify</strong> execution harness with automated verification gates, bounded retries, model/tool fallback, and <strong>circuit-breaker lockout</strong> — so failing designs or unverified outputs stop cleanly instead of bluffing a pass.</p>
      <ul>
        <li>Paired with separate Python first-pass electrical/thermal and materials screening scripts (e.g., LFP thermal balance, composite coupon screening) to narrow down designs <em>before</em> physical rig builds.</li>
        <li>Physical bench testing — not software alone — provides final validation for COP, electrical arcs, fire ratings, and structural loads.</li>
      </ul>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------
# 5. PARTNERSHIP FRAMING
# ---------------------------------------------------------
st.markdown('<div id="partnership"></div>', unsafe_allow_html=True)
st.markdown("## Partnership & Structure Discussion Points")

d1, d2 = st.columns(2)
with d1:
    st.markdown(
        """
        <div class="light-card">
          <span class="stage-badge stage-active">Capital &amp; Corporate Structure</span>
          <h4>Seed / POC Pathway</h4>
          <ul>
            <li>Target alignment on a clean Australian Pty Ltd + formal IP Assignment Deed for the scoped Phase-1 / Phase-2 filings once terms are agreed.</li>
            <li>Budget sized strictly around the Phase-1 5 kW closed-loop POC first before committing capital to 100 kW hardware.</li>
          </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )
with d2:
    st.markdown(
        """
        <div class="light-card gold">
          <span class="stage-badge stage-next">Workshop Alignment · Muswellbrook MMC</span>
          <h4>Milestone-Based Collaboration</h4>
          <ul>
            <li>Open to discussing milestone-vested workshop equity/warrants tied to physical DFM, fabrication, and test-rig milestones at Muswellbrook MMC.</li>
            <li>R&amp;D Tax Incentive eligibility and regional grant pathways to be confirmed with a registered tax/grant advisor.</li>
          </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ---------------------------------------------------------
# 6. HONEST DUE DILIGENCE READINESS CHECKLIST
# ---------------------------------------------------------
st.markdown('<div id="due-diligence"></div>', unsafe_allow_html=True)
st.markdown("## 14-Day Due Diligence Readiness Pack")
st.caption("High-level summaries are visible here; full technical packs are shared only after a signed Mutual NDA PDF.")

dd_rows = [
    {
        "Workstream": "IP Australia Filing Register",
        "Deliverable": "7 lodged provisionals (`2026908832`–`2026910183`) & Oct–Dec 2027 deadline log",
        "Access Tier": "Summary Ready Now · Lodged PDFs Post-NDA",
        "Status": "Ready (summary)",
    },
    {
        "Workstream": "Phase-1 5 kW Loop Spec & Test Plan",
        "Deliverable": "Component shortlist (PV/PVT, ~40 kWh LFP, heat pump) + data-logging protocol",
        "Access Tier": "Unlocked Under Signed Mutual NDA",
        "Status": "Confirm before Jan 11",
    },
    {
        "Workstream": "Mechanical / Enclosure CAD",
        "Deliverable": "CAD concepts & revision pack for prototype frame / enclosure",
        "Access Tier": "Unlocked Under Signed Mutual NDA",
        "Status": "Post-NDA transfer",
    },
    {
        "Workstream": "Verification Harness & Screening Scripts",
        "Deliverable": "PLE verification harness (`ple_submission`) + Python screening scripts",
        "Access Tier": "Live Demo Available · Raw Code Post-NDA",
        "Status": "Ready (demo)",
    },
    {
        "Workstream": "Corporate & IP Assignment",
        "Deliverable": "Pty Ltd incorporation & IP Assignment Deed drafted with legal counsel",
        "Access Tier": "Term-Sheet Stage",
        "Status": "Pending term sheet",
    },
]

dd_filter = st.segmented_control(
    "Filter due diligence pack",
    ["All Items", "Summary Ready Now", "Post-NDA / Term Sheet"],
    default="All Items",
    key="melt_dd_filter",
) or "All Items"

df_dd = pd.DataFrame(dd_rows)
if dd_filter == "Summary Ready Now":
    df_dd = df_dd[df_dd["Status"].str.startswith("Ready")]
elif dd_filter == "Post-NDA / Term Sheet":
    df_dd = df_dd[df_dd["Access Tier"].str.contains("NDA|Term-Sheet")]

st.dataframe(
    df_dd,
    width="stretch",
    hide_index=True,
    alt="14-day due diligence readiness checklist for The Melt Accelerator and Melt Ventures.",
)

st.caption(
    f"© 2026–2027 Guardian Power · Confidential Partner Portal (`noindex, nofollow`) · "
    f"Watermarked for {rev_name} ({rev_org})."
)
