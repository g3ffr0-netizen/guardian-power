"""Private Partner Portal for The Melt Accelerator & Melt Ventures (/partners-melt)."""
from __future__ import annotations

import hmac
import os
import pandas as pd
import streamlit as st


def _expected_code() -> str:
    try:
        secret_val = st.secrets.get("MELT_PORTAL_CODE", None)
    except Exception:
        secret_val = None
    return str(secret_val or os.getenv("MELT_PORTAL_CODE", "MELT2027")).strip()


def _render_print_brief_html() -> str:
    """Return a clean, standalone printable executive brief HTML file for Print / Save PDF."""
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="robots" content="noindex, nofollow">
<title>Guardian Power — Executive Partner Brief (The Melt Accelerator & Melt Ventures)</title>
<style>
  body { font-family: system-ui, -apple-system, Segoe UI, sans-serif; color: #0F172A; max-width: 900px; margin: 24px auto; padding: 0 20px; line-height: 1.5; }
  h1 { margin: 0 0 4px 0; font-size: 24px; }
  h2 { margin-top: 22px; font-size: 16px; border-bottom: 2px solid #06B6D4; padding-bottom: 4px; color: #0F172A; }
  .sub { color: #475569; font-size: 13px; margin-bottom: 16px; }
  .grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 12px; }
  .card { border: 1px solid #CBD5E1; border-radius: 8px; padding: 12px; background: #F8FAFC; }
  .badge { display: inline-block; background: #0F172A; color: #F8FAFC; font-size: 11px; padding: 2px 8px; border-radius: 999px; font-weight: 700; }
  ul { margin: 6px 0 0 18px; padding: 0; }
  li { margin-bottom: 4px; font-size: 13px; }
  @media print { .no-print { display: none; } body { margin: 0; } }
</style>
</head>
<body>
<div class="no-print" style="text-align:right;margin-bottom:12px;">
  <button onclick="window.print()" style="padding:8px 14px;background:#0F172A;color:#fff;border:none;border-radius:6px;cursor:pointer;font-weight:700;">Print / Save as PDF</button>
</div>
<span class="badge">CONFIDENTIAL PARTNER BRIEF · PREPARED FOR THE MELT ACCELERATOR &amp; MELT VENTURES</span>
<h1>Guardian Power — Modular High-Voltage Direct-DC Power &amp; Zero-Water Thermal Platform</h1>
<div class="sub">Founder: Geoff Leaudais · Central Coast, NSW · 0448 001 788 · g3ffr0@gmail.com</div>

<h2>1. Key Platform Metrics &amp; IP</h2>
<ul>
  <li><strong>Voltage Bus:</strong> 400V–1,000V DC (scalable to 1,500V DC) — eliminates multi-stage AC-DC-AC conversion losses.</li>
  <li><strong>IP Protection:</strong> 4 Australian Provisional Patents Lodged (<code>2026908832</code>, <code>2026908900</code>, <code>2026909797</code>, <code>2026909980</code>).</li>
  <li><strong>Local Pilot:</strong> 100 kW behind-the-meter Direct-DC microgrid &amp; zero-water green compute node (Central Coast, NSW).</li>
  <li><strong>Hardware-Enforced Sovereign Cyber-Airlock (<code>2026909980</code>):</strong> Air-gapped analog Sentinel bus (&lt;50 ns solid-state SiC isolation), decoupled TPM &amp; zero-cloud edge architecture for Defence, Government, Financial Compute, Mining, and Rail.</li>
</ul>

<h2>2. Four Multi-Billion-Dollar Global Verticals</h2>
<div class="grid">
  <div class="card"><strong>Utility Power &amp; Green Data Centres</strong><br>400V–1,500V Direct-DC busbars scaling from 100 kW pods to multi-MW stations with 800°C–1,000°C refractory basalt thermal storage.</div>
  <div class="card"><strong>Shipping &amp; Maritime</strong><br>Hermetically sealed, desiccant-purged isothermal enclosures with mica/aerogel zero-propagation barriers and ≥50–75 mm directed gas-venting exhaust manifold.</div>
  <div class="card"><strong>Mining &amp; Heavy Resources (60°C+)</strong><br>Closed-loop liquid cooling directly off the HV Direct-DC bus; 12%–20% SOC priority reserve for BMS/chiller in 50°C–60°C+ Pilbara/outback ambient heat.</div>
  <div class="card"><strong>Trains &amp; High-Speed Rail</strong><br>800V–1,000V DC traction/auxiliary bus pairing LFP cartridges with parallel ultracapacitor surge shield (0.2C–0.5C cell smoothing) and active constant-current pre-charge.</div>
</div>

<h2>3. PLE Engine, MedTech Expansion &amp; Partnership Structure</h2>
<ul>
  <li><strong>PLE Engine:</strong> Coupled multi-physics, thermal, electrical, fluid-flow, and mechanical pre-build simulation (dew-point, 60°C derating, HV pre-charge transients, cell swelling, vent flow) — also offered as an on-call diagnostic asset for The Melt's engineering team and cohort.</li>
  <li><strong>MedTech, Neuro-Robotics &amp; Cognitive Exoskeleton Vault (Phase 2+ / Licensing / Spin-Out):</strong> Sonny &amp; Roz Protocols (deterministic EV/NDIS clinical &amp; Parkinson's motor-fluctuation care), "The Patch" &amp; Powered Physical Exoskeleton (hardware-enforced electromagnetic/friction fall-prevention killswitch), and Aether-Link BCI (≤0.78°C thermal shunt, 1,730:1 AER compression, ≤4.2 ms latency) — directly aligned to Melt Ventures' IoT (Medical Tech, Safety, Sensors) &amp; Advanced Manufacturing (Automation &amp; Robotics) mandates while keeping Phase 1 locked on the 100 kW Direct-DC Skid.</li>
  <li><strong>Melt Ventures Seed Capital:</strong> $100,000–$1.5M initial seed round (up to $1.5M follow-on), clean Australian Pty Ltd holding 100% of all 4 provisionals via IP Assignment Deed.</li>
  <li><strong>Milestone-Vested Workshop Equity (The Melt MMC):</strong> Additional 2%–5% milestone-vested equity/warrants earned as Muswellbrook MMC (Upper Hunter — strategically positioned alongside mining, heavy-rail, and power-generation corridors) delivers DFM, prototyping, and test validation.</li>
  <li><strong>Execution Roadmap:</strong> Stage 1 Prove (Q1 2027) → Stage 2 Prototype (Q1–Q2 2027) → Stage 3 Pilot (Q2–Q3 2027, 43.5% R&amp;D Tax Incentive) → Stage 4 Produce &amp; Scale (Q4 2027+, PCT filings).</li>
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
        font-size: 2rem;
        line-height: 1.2;
        margin: 0 0 10px 0;
      }
      .melt-hero p {
        color: #CBD5E1;
        font-size: 1.02rem;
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
      .airlock-card {
        background: linear-gradient(145deg, #F8FAFC 0%, #ECFEFF 100%);
        color: #0F172A;
        border: 1px solid #67E8F9;
        border-left: 6px solid #06B6D4;
        border-radius: 12px;
        padding: 18px 22px;
        margin-top: 12px;
        margin-bottom: 12px;
      }
      .airlock-card h3 { color: #0F172A; margin: 0 0 8px 0; }
      .airlock-card p, .airlock-card li { color: #1E293B; font-size: 0.95rem; line-height: 1.55; }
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

# ---------------------------------------------------------
# ACCESS CODE GATE
# ---------------------------------------------------------
st.session_state.setdefault("melt_unlocked", False)
expected_code = _expected_code()

if st.query_params.get("access") == expected_code:
    st.session_state["melt_unlocked"] = True

if not st.session_state["melt_unlocked"]:
    _, center, _ = st.columns([1, 1.6, 1])
    with center:
        st.markdown(
            """
            <div class="melt-hero" style="margin-top: 2rem;">
              <div class="melt-kicker">🔒 Private Partner Portal · No-Index</div>
              <h1 style="font-size:1.55rem;">Guardian Power × The Melt Accelerator &amp; Melt Ventures</h1>
              <p>Confidential technical architecture, IP portfolio, partnership structure, and 14-day due diligence pack prepared for Brett Thomas &amp; Melt Ventures.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        with st.form("melt_access_form"):
            entered = st.text_input("Partner Access Code", type="password", placeholder="Enter access code", key="melt_code_input")
            remember = st.checkbox("Remember this browser session", value=True, key="melt_remember")
            submitted = st.form_submit_button("Unlock Partner Portal", type="primary", width="stretch")

        if submitted:
            if hmac.compare_digest(entered.strip(), expected_code):
                st.session_state["melt_unlocked"] = True
                if remember:
                    st.query_params["access"] = expected_code
                st.rerun()
            else:
                st.error("Invalid access code. Please check your invitation email or contact Geoff Leaudais (0448 001 788).")
        st.caption("Protected route (`noindex, nofollow`). Detailed CAD, schematics & full BOM remain subject to Mutual NDA.")
    st.stop()


# ---------------------------------------------------------
# STICKY TOP BAR + PRINT / LOCK CONTROLS
# ---------------------------------------------------------
st.markdown(
    """
    <div class="melt-topbar">
      <div class="melt-brand">⚡ GUARDIAN POWER <span>× THE MELT ACCELERATOR &amp; MELT VENTURES</span></div>
      <div class="melt-nav">
        <a href="#overview">Overview &amp; Vision</a>
        <a href="#pilot">100 kW Pilot</a>
        <a href="#verticals">Global Verticals</a>
        <a href="#ple-engine">PLE Engine</a>
        <a href="#medtech-vault">MedTech &amp; Robotics</a>
        <a href="#partnership">Deal &amp; Milestones</a>
        <a href="#due-diligence">Due Diligence Pack</a>
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)

c_act1, c_act2, c_act3 = st.columns([3.2, 1.3, 0.9], vertical_alignment="center")
with c_act1:
    st.caption("Founder: **Geoff Leaudais** (Central Coast, NSW · `0448 001 788` · `g3ffr0@gmail.com`) · Executive Review: **11 Jan 2027**")
with c_act2:
    st.download_button(
        "🖨️ Print / Save PDF Brief",
        data=_render_print_brief_html().encode("utf-8"),
        file_name="Guardian_Power_Melt_Executive_Brief.html",
        mime="text/html",
        width="stretch",
        key="melt_dl_brief",
        help="Download the clean printable executive brief (open & press Ctrl+P -> Save as PDF).",
    )
with c_act3:
    if st.button("🔒 Lock Portal", width="stretch", key="melt_lock_btn"):
        st.session_state["melt_unlocked"] = False
        st.query_params.pop("access", None)
        st.rerun()

# ---------------------------------------------------------
# 1. EXECUTIVE HERO & KEY METRICS STRIP
# ---------------------------------------------------------
st.markdown('<div id="overview"></div>', unsafe_allow_html=True)
st.markdown(
    """
    <div class="melt-hero">
      <div class="melt-kicker">Australian Sovereign Clean-Tech Hardware · Upper Hunter (Muswellbrook MMC) &amp; Central Coast, NSW</div>
      <h1>Modular High-Voltage Direct-DC Power &amp; Zero-Water Thermal Platform</h1>
      <p>Proving a 100 kW behind-the-meter Direct-DC microgrid and green compute pilot on the Central Coast NSW—engineered to scale across multi-billion-dollar global energy, maritime, mining, and rail infrastructure.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

m1, m2, m3, m4 = st.columns(4)
m1.metric("Voltage Bus", "400V–1,000V DC", "Scalable to 1,500V DC", delta_color="off")
m2.metric("IP Status", "4 Provisionals", "2026908832 · 8900 · 9797 · 9980", delta_color="off")
m3.metric("Local Pilot", "100 kW Direct-DC", "Zero-Water Compute · Central Coast", delta_color="off")
m4.metric("Thermal & Water", "Zero Water", "Eliminates AC-DC-AC losses", delta_color="off")

# ---------------------------------------------------------
# 2. 100 kW PILOT & HARDWARE-ENFORCED SOVEREIGN CYBER-AIRLOCK
# ---------------------------------------------------------
st.markdown('<div id="pilot"></div>', unsafe_allow_html=True)
st.markdown("## 🔋 100 kW Central Coast Pilot & Sovereign Architecture")

p_col1, p_col2 = st.columns(2)
with p_col1:
    st.markdown(
        """
        <div class="light-card">
          <h4>100 kW Behind-the-Meter Direct-DC Pilot</h4>
          <ul>
            <li><strong>Commercial Off-the-Shelf Foundation:</strong> Built on proven industrial power electronics, LFP cartridges, and standard liquid-cooling hardware—zero exotic materials or unproven science.</li>
            <li><strong>Proprietary IP Layer:</strong> Value sits in the integrated HV Direct-DC busbar topology, zero-water thermal loop control, and hardware-enforced cyber isolation.</li>
            <li><strong>Onshore Build Priority:</strong> Engineered for Design for Manufacture (DFM) and physical assembly at The Melt's <strong>Muswellbrook MMC</strong> in the Upper Hunter—strategically positioned right alongside Australia's mining, heavy-rail, and power-generation corridors.</li>
          </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )
with p_col2:
    st.markdown(
        """
        <div class="light-card emerald">
          <h4>Four Lodged IP Australia Provisional Patents</h4>
          <ul>
            <li><strong>#2026908832</strong> — Direct-DC Microgrid &amp; Zero-Water Thermal Loop Architecture</li>
            <li><strong>#2026908900</strong> — Modular Isothermal Battery &amp; Blind-Mate Cartridge Containment</li>
            <li><strong>#2026909797</strong> — Integrated Renewable / High-Density Compute Power Coupling</li>
            <li><strong>#2026909980</strong> — Hardware-Enforced Sovereign Cyber-Airlock &amp; Analog Sentinel Bus</li>
          </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown(
    """
    <div class="airlock-card">
      <h3>🛡️ Hardware-Enforced Sovereign Cyber-Airlock (Provisional #2026909980)</h3>
      <ul>
        <li><strong>Air-Gapped Analog "Sentinel" Bus:</strong> &lt;50 ns solid-state SiC hardware isolation that physically overrides compromised, spoofed, or hijacked digital firmware.</li>
        <li><strong>Decoupled TPM &amp; Zero-Cloud Edge Architecture:</strong> Eliminates remote VPP hijacks, cloud outages, and supply-chain cellular backdoors by keeping critical power protection strictly local and deterministic.</li>
        <li><strong>Sovereign Target Fit:</strong> Purpose-built for Defence, Government, Financial Compute, Mining, and Rail infrastructure—directly matching Melt Ventures' IoT Safety &amp; Advanced Power Systems mandate.</li>
      </ul>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------
# 3. FOUR SCALABLE MULTI-BILLION-DOLLAR VERTICALS
# ---------------------------------------------------------
st.markdown('<div id="verticals"></div>', unsafe_allow_html=True)
st.markdown("## 🌍 Four Scalable Multi-Billion-Dollar Verticals")

v_tab1, v_tab2, v_tab3, v_tab4 = st.tabs(
    [
        "⚡ Utility Power & Green Data Centres",
        "🚢 Shipping & Maritime",
        "⛏️ Mining & Heavy Resources (60°C+)",
        "🚄 Trains & High-Speed Rail",
    ]
)

with v_tab1:
    st.markdown(
        """
        <div class="light-card">
          <h3>Utility Power Stations &amp; Green Data Centres</h3>
          <p>Modular <strong>400V–1,500V Direct-DC busbar architecture</strong> eliminating intermediate inverter conversion losses; scales from <strong>100 kW containerized microgrids and green compute pods</strong> up to multi-MW power stations paired with <strong>800°C–1,000°C refractory basalt thermal storage</strong> and heat-recovery loops.</p>
          <ul>
            <li>Zero evaporative water consumption for sovereign AI/compute cooling.</li>
            <li>Direct-DC delivery cuts parasitic AC-DC-AC heat load inside the data hall.</li>
          </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )

with v_tab2:
    st.markdown(
        """
        <div class="light-card emerald">
          <h3>Shipping &amp; Maritime (Enclosed Vented Batteries)</h3>
          <p><strong>Hermetically sealed, desiccant-purged isothermal enclosures</strong> blocking corrosive salt air and condensation, integrating <strong>mica/aerogel zero-propagation barriers</strong> between <strong>5 kWh blind-mate cartridges</strong> and a <strong>≥50–75 mm directed gas-venting exhaust manifold</strong> with deflagration relief.</p>
          <ul>
            <li>Engineered for marine engine-room safety and rapid cartridge swap-outs.</li>
            <li>Active dew-point protection prevents internal corrosion in humid sea air.</li>
          </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )

with v_tab3:
    st.markdown(
        """
        <div class="light-card gold">
          <h3>Mining &amp; Heavy Resources (Heat-Proof 60°C+)</h3>
          <p><strong>Closed-loop liquid cooling powered directly off the HV Direct-DC bus</strong> (eliminating dust-clogged air filters), with <strong>priority load shedding reserving 12%–20% State of Charge</strong> exclusively for the BMS and chiller to prevent thermal runaway in <strong>50°C–60°C+ Pilbara/outback ambient conditions</strong>.</p>
          <ul>
            <li>Sealed against conductive red dust and remote diesel-microgrid transients.</li>
            <li>Deterministic hardware Sentinel protection independent of site internet/cloud links.</li>
          </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )

with v_tab4:
    st.markdown(
        """
        <div class="light-card">
          <h3>Trains &amp; High-Speed Rail</h3>
          <p>High-voltage <strong>800V–1,000V DC traction and auxiliary architecture</strong> pairing LFP cartridges with a <strong>parallel ultracapacitor surge shield</strong> to absorb millisecond-to-second regenerative braking spikes (keeping battery cells within smooth <strong>0.2C–0.5C</strong> currents) alongside <strong>active constant-current pre-charging</strong>.</p>
          <ul>
            <li>Dramatically extends battery cycle life under high-frequency braking/acceleration.</li>
            <li>Eliminates pre-charge contactor welding and bus inrush faults.</li>
          </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ---------------------------------------------------------
# 4. THE PLE ENGINE — STRATEGIC TECHNICAL ADVANTAGE
# ---------------------------------------------------------
st.markdown('<div id="ple-engine"></div>', unsafe_allow_html=True)
st.markdown(
    """
    <div class="ple-band">
      <div class="melt-kicker">Pre-Build Digital Verification &amp; Ecosystem Asset</div>
      <h3>⚙️ The PLE Engine — Strategic Technical Advantage</h3>
      <p><strong>What It Does:</strong> Coupled multi-physics, thermal, electrical, fluid-flow, and mechanical simulation used to stress-test extreme edge cases <em>before cutting metal</em>:</p>
      <ul>
        <li>Dew-point condensation margins inside hermetically sealed marine/outback enclosures</li>
        <li>60°C+ ambient chiller derating &amp; priority BMS/cooling SOC reserve modeling</li>
        <li>High-voltage DC pre-charge transients, ultracapacitor surge absorption, cell swelling, and ≥50–75 mm vent gas flow dynamics</li>
      </ul>
      <p style="margin-top:10px;"><strong>Ecosystem Value to The Melt:</strong> As part of a long-term partnership, Geoff Leaudais and the PLE Engine will be made available as an <strong>on-call diagnostic and engineering problem-solving asset</strong> to help unblock technical bottlenecks across The Melt's engineering team and broader hardware portfolio startups.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------
# 4B. MEDTECH, NEURO-ROBOTICS & COGNITIVE EXOSKELETON EXPANSION
# ---------------------------------------------------------
st.markdown('<div id="medtech-vault"></div>', unsafe_allow_html=True)
st.markdown("## 🧬 MedTech, Neuro-Robotics & Cognitive Exoskeleton Expansion")
st.caption(
    "Extending our deterministic control and hardware-safety IP across Melt Ventures' **IoT (Medical Technologies, Safety, Sensors)** and **Advanced Manufacturing (Automation & Robotics, Deep Tech)** themes."
)

mt1, mt2, mt3 = st.columns(3)
with mt1:
    st.markdown(
        """
        <div class="light-card">
          <span class="stage-badge stage-active">Cognitive &amp; Clinical SaaS</span>
          <h4>1. The Sonny &amp; Roz Protocols</h4>
          <ul>
            <li><strong>Sonny Protocol:</strong> Deterministic Expected Value (EV) decision engine managing daily Energy MP budgets, Quest Board workload gating, and real-time <em>Voice Decipher</em> behavioral analytics for NDIS, neurodivergent support, and clinical care.</li>
            <li><strong>Roz Protocol:</strong> Real-time physiological &amp; behavioral deciphering (e.g., Parkinson's motor fluctuations), Cognitive Veto safety gating, and automated Carer Shield lockdown.</li>
          </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )
with mt2:
    st.markdown(
        """
        <div class="light-card emerald">
          <span class="stage-badge stage-next">Automation &amp; Robotics</span>
          <h4>2. The "Patch" &amp; Powered Physical Exoskeleton</h4>
          <ul>
            <li><strong>Closed-Loop Telemetry Control:</strong> Bridges neural/physiological telemetry (compatible with Aether-Link BCI) directly to powered exoskeleton actuators for mechanical joint load distribution.</li>
            <li><strong>Hardware-Enforced Killswitch:</strong> Deterministic safety override commanding motor controllers to apply electromagnetic and friction joint braking to prevent falls.</li>
          </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )
with mt3:
    st.markdown(
        """
        <div class="light-card gold">
          <span class="stage-badge stage-planned">Deep Tech · IP Vault</span>
          <h4>3. Aether-Link BCI IP Vault</h4>
          <ul>
            <li><strong>Thermal &amp; Power Architecture:</strong> High-channel cortical interface with CVD-diamond / pyrolytic-graphite thermal shunt (<strong>≤0.78°C</strong> tissue rise at 150 mW) and low-impedance subcutaneous Direct-DC power.</li>
            <li><strong>On-Implant Compression:</strong> <strong>1,730:1</strong> on-implant AER neural compression delivering <strong>≤4.2 ms</strong> end-to-end latency.</li>
          </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.info(
    "**Commercial Framing & Phase-1 Focus:** The **100 kW Direct-DC Microgrid & Sovereign Skid** remains the primary Phase-1 build focus for **Muswellbrook MMC** (Upper Hunter — right alongside mining, heavy-rail, and power-generation corridors). "
    "**Sonny/Roz** (SaaS / NDIS clinical tooling) and the **Powered Exoskeleton / Aether-Link BCI** portfolio represent high-upside MedTech licensing, co-development, or dedicated spin-out pathways.",
)

# ---------------------------------------------------------
# 5. TWO-TIER PARTNERSHIP & FOUR-STAGE EXECUTION ROADMAP
# ---------------------------------------------------------
st.markdown('<div id="partnership"></div>', unsafe_allow_html=True)
st.markdown("## 🤝 Partnership Deal Structure & Staged Milestones")

d1, d2 = st.columns(2)
with d1:
    st.markdown(
        """
        <div class="light-card">
          <span class="stage-badge stage-active">Tier 1 · Lead Investor</span>
          <h3>Melt Ventures Seed Capital</h3>
          <ul>
            <li><strong>Target Ticket:</strong> $100,000 – $1.5M initial seed round (with up to $1.5M follow-on capacity) aligned to Melt Ventures' Impact, Clean Tech, IoT Safety, and Advanced Manufacturing mandate.</li>
            <li><strong>Corporate Structure:</strong> Clean Australian Pty Ltd incorporated upon term-sheet alignment, holding <strong>100% ownership of all four provisional patents</strong> (<code>2026908832</code>, <code>2026908900</code>, <code>2026909797</code>, <code>2026909980</code>) via formal IP Assignment Deed.</li>
          </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )
with d2:
    st.markdown(
        """
        <div class="light-card gold">
          <span class="stage-badge stage-next">Tier 2 · Workshop Alignment</span>
          <h3>Sweetened Milestone-Vested Workshop Equity (The Melt MMC)</h3>
          <ul>
            <li><strong>Bonus Equity / Warrants:</strong> Additional <strong>2%–5% milestone-vested equity/warrants</strong> offered on top of standard seed terms, earned directly as The Melt's Modern Manufacturing Centre (MMC) team delivers physical engineering, DFM, prototyping, and test-validation milestones.</li>
            <li><strong>Ecosystem Reciprocity:</strong> Includes direct PLE Engine modeling and technical troubleshooting support for The Melt's broader hardware cohort.</li>
          </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown("### Four-Stage Execution Roadmap (Prove → Prototype → Pilot → Produce)")
r1, r2, r3, r4 = st.columns(4)
with r1:
    st.markdown(
        """
        <div class="light-card emerald">
          <span class="stage-badge stage-active">Active · Q1 2027</span>
          <h4>Stage 1: PROVE</h4>
          <p>Executive review with Brett Thomas (11 Jan), 14-day technical &amp; IP due diligence, Pty Ltd incorporation &amp; 4-patent IP assignment, PLE Engine validation baseline.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
with r2:
    st.markdown(
        """
        <div class="light-card gold">
          <span class="stage-badge stage-next">Next · Q1–Q2 2027</span>
          <h4>Stage 2: PROTOTYPE</h4>
          <p>DFM in Muswellbrook MMC (Upper Hunter — alongside mining, heavy-rail &amp; power-generation corridors), sheet-metal &amp; composite enclosure fabrication, HV Direct-DC busbar, analog Sentinel airlock &amp; thermal loop assembly, compliance engineering.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
with r3:
    st.markdown(
        """
        <div class="light-card">
          <span class="stage-badge stage-planned">Planned · Q2–Q3 2027</span>
          <h4>Stage 3: PILOT</h4>
          <p>Commissioning &amp; live load-testing of the 100 kW Central Coast Direct-DC microgrid &amp; zero-water compute pilot; matched <strong>43.5% R&amp;D Tax Incentive</strong> &amp; regional NSW grants.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
with r4:
    st.markdown(
        """
        <div class="light-card">
          <span class="stage-badge stage-planned">Planned · Q4 2027+</span>
          <h4>Stage 4: PRODUCE &amp; SCALE</h4>
          <p>Commercial unit production, corporate / council / defence / mining pilot deployments, PCT international patent filings, and Series A / follow-on scale-up round.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ---------------------------------------------------------
# 6. 14-DAY DUE DILIGENCE READINESS CHECKLIST
# ---------------------------------------------------------
st.markdown('<div id="due-diligence"></div>', unsafe_allow_html=True)
st.markdown("## 📂 14-Day Due Diligence Readiness Pack")
st.caption("High-level summaries are ready for immediate review; detailed schematics, CAD models, and full BOM unlock immediately upon Mutual NDA.")

dd_rows = [
    {
        "Workstream": "IP Australia Provisional Filings",
        "Deliverable": "4 Lodged Provisionals (#2026908832, #2026908900, #2026909797, #2026909980)",
        "Access Tier": "Summary Ready Now · Full Specs Under NDA",
        "Status": "✅ Ready",
    },
    {
        "Workstream": "Mechanical & Enclosure CAD",
        "Deliverable": "Onshape 3D CAD Models (100 kW Skid, 5 kWh Blind-Mate Cartridges, Exhaust Manifold)",
        "Access Tier": "Unlocked Under Mutual NDA",
        "Status": "✅ Ready",
    },
    {
        "Workstream": "PLE Engine Validation",
        "Deliverable": "Multi-Physics Stress-Test Outputs (60°C Derating, Dew-Point, HV Pre-Charge, Vent Flow)",
        "Access Tier": "Summary Ready Now · Raw Models Under NDA",
        "Status": "✅ Ready",
    },
    {
        "Workstream": "100 kW Pilot Budget & BOM",
        "Deliverable": "Off-the-Shelf Hardware Bill of Materials, Muswellbrook MMC Build Schedule & Costing",
        "Access Tier": "Unlocked Under Mutual NDA",
        "Status": "✅ Ready",
    },
    {
        "Workstream": "Corporate & IP Assignment",
        "Deliverable": "Clean Australian Pty Ltd Incorporation Plan & 4-Patent IP Assignment Deed Readiness",
        "Access Tier": "Ready for Term-Sheet Alignment",
        "Status": "✅ Ready",
    },
]

dd_filter = st.segmented_control(
    "Filter Due Diligence Pack",
    ["All Items", "Summary Ready Now", "Under Mutual NDA"],
    default="All Items",
    key="melt_dd_filter",
) or "All Items"

df_dd = pd.DataFrame(dd_rows)
if dd_filter == "Summary Ready Now":
    df_dd = df_dd[df_dd["Access Tier"].str.contains("Summary Ready|Term-Sheet")]
elif dd_filter == "Under Mutual NDA":
    df_dd = df_dd[df_dd["Access Tier"].str.contains("NDA")]

st.dataframe(
    df_dd,
    width="stretch",
    hide_index=True,
    alt="14-day due diligence readiness checklist for The Melt Accelerator and Melt Ventures",
)

st.caption("© 2026–2027 Guardian Power · Confidential Partner Portal (`noindex, nofollow`) · Prepared for Brett Thomas, The Melt Accelerator & Melt Ventures.")
