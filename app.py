import streamlit as st
import json
import os

# --- Page Configuration ---
st.set_page_config(
    page_title="THE BIG PICTURE | Studio OS (EP01)",
    page_icon="🌐",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom High-End Bloomberg / Dark Theme CSS
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif;
    }
    
    .stApp {
        background-color: #06080D;
        color: #E2E8F0;
    }
    
    .glass-card {
        background: rgba(17, 24, 39, 0.7);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 12px;
        padding: 18px;
        margin-bottom: 14px;
    }
    
    .gold-accent {
        color: #E5A93B;
        font-family: 'JetBrains Mono', monospace;
    }
    
    .stTextArea textarea {
        background-color: #0B0F17 !important;
        color: #F8FAFC !important;
        border: 1px solid #1F2937 !important;
        border-radius: 8px !important;
        font-family: 'Plus Jakarta Sans', sans-serif !important;
    }
    
    .stTextInput input {
        background-color: #0B0F17 !important;
        color: #F8FAFC !important;
        border: 1px solid #1F2937 !important;
        border-radius: 8px !important;
    }
</style>
""", unsafe_allow_html=True)

# Persistence JSON file path
DATA_FILE = "ep01_studio_data.json"

DEFAULT_EP01 = {
    "title": "The FII vs DII Civil War: How Indian SIPs Broke Wall Street",
    "fii_stat": "₹1,14,445 Crore",
    "dii_stat": "₹1,07,251 Crore",
    "demat_stat": "18.5+ Crore",
    "notes": """### Core Quantitative Dossier
- October 2024: FIIs dumped ₹1,14,445 Crore ($13.6B), the largest single-month sell-off in Indian capital market history (surpassing Lehman Oct 2008).
- DII Inflow: ₹1,07,251 Crore absorbed via monthly retail SIPs recording ₹25,322+ Crore.
- Net Market Impact: Nifty corrected only ~6.2% instead of the 20-30% crashes observed during 1997 or 2008.
- Structural Shift: India's retail investor base transformed into a sovereign counterweight against Wall Street liquidity shocks.""",
    "script": """[00:00 - 00:08 | Hook]
Wall Street ke top bankers ne October mein India se ek lakh chaudah hazaar crore rupaye nikaal liye. Itna bada dump 2008 ke Lehman Brothers crash mein bhi nahi hua tha!

[00:08 - 00:25 | The Trap]
Hisaab se Indian stock market ko kam se kam 20 se 25 percent crash ho jaana chahiye tha, aur rupee freefall mein girna chahiye tha. Kyunki pichle tees saalon se yahi ho raha tha—FIIs ne button dabaya, aur Dalal Street ghutno par aa gayi.

[00:25 - 00:50 | The Retail Fortress]
Lekin is baar ek aisi cheez hui jisne New York aur Hong Kong ke fund managers ko shock kar diya. Nifty crash hona toh door, siraf chhe percent hila. Kyun? Kyunki jis waqt foreign funds bech rahe the, theek usi waqt Bharat ke aam logon ne apni monthly SIPs ke zariye ek lakh saat hazaar crore rupaye market mein daal diye!

[00:50 - 01:12 | The Shift]
2020 mein India mein sirf chaar crore demat accounts the—aaj atharah crore se zyada log market mein hain. Monthly SIP pachchis hazaar crore cross kar chuki hai.

[01:12 - 01:25 | The Big Picture Conclusion]
Wall Street ko lagta tha woh jab chahe Bharat ki economy ko hold pe daal sakte hain. Unhe nahi pata tha ki Tier-2 aur Tier-3 shehron ke middle class ne milkar duniya ka sabse bada financial fortress khada kar diya hai. This is The Big Picture, follow karo for raw market truths.""",
    "media_cues": """1. TradingView Nifty 50 October-November 2024 candle chart overlay
2. Foreign Institutional Investors (FII) vs Domestic Institutional Investors (DII) monthly bar chart
3. B-Roll of Wall Street New York charging bull in rain
4. B-Roll of Mumbai BSE Phiroze Jeejeebhoy Towers with Indian Tricolor
5. Split screen showing SIP monthly growth curve (₹3,000 Cr in 2016 to ₹25,000+ Cr in 2024/2026)"""
}

# Load data
if "ep01_data" not in st.session_state:
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                st.session_state.ep01_data = json.load(f)
        except Exception:
            st.session_state.ep01_data = DEFAULT_EP01
    else:
        st.session_state.ep01_data = DEFAULT_EP01

data = st.session_state.ep01_data

# --- Sidebar: Tree Structure ---
st.sidebar.markdown("""
<div style="border-bottom: 1px solid #1F2937; padding-bottom: 12px; margin-bottom: 16px;">
    <h3 style="margin: 0; color: #E5A93B; font-family: 'JetBrains Mono';">🌳 Project Tree</h3>
    <p style="margin: 4px 0 0 0; font-size: 11px; color: #94A3B8;">Host: <b>Saransh Nijhawan</b></p>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("""
**Root:** `🌐 THE BIG PICTURE`  
└── **Branch:** `📁 EP01: FII vs DII Civil War`  
&nbsp;&nbsp;&nbsp;&nbsp;├── 📰 Leaf 1: News & Facts Dossier  
&nbsp;&nbsp;&nbsp;&nbsp;├── 🎙️ Leaf 2: Master Audio Script  
&nbsp;&nbsp;&nbsp;&nbsp;├── 🖼️ Leaf 3: Visual & Photo Board  
&nbsp;&nbsp;&nbsp;&nbsp;└── 🎞️ Leaf 4: Timeline Sequence  
""")

st.sidebar.markdown("---")
st.sidebar.markdown("### ⚡ 15-Min Reel Benchmark")
st.sidebar.caption("• Script to Voiceover: ~2 mins\n• Visuals & Charts Drag-drop: ~8 mins\n• Auto-Captions: ~2 mins\n• Export: ~2 mins")

if st.sidebar.button("🔄 Reset to Default Research"):
    st.session_state.ep01_data = DEFAULT_EP01
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(DEFAULT_EP01, f, indent=2)
    st.rerun()

# --- Main Workstation Header ---
col_head1, col_head2 = st.columns([3, 1])
with col_head1:
    st.markdown('<div class="gold-accent" style="font-size: 12px;">STUDIO OS &bull; ACTIVE EPISODE</div>', unsafe_allow_html=True)
    st.markdown('<h1 style="margin: 0; font-size: 26px;">THE BIG PICTURE: EP01 Studio</h1>', unsafe_allow_html=True)
with col_head2:
    st.markdown("""
    <div style="text-align: right; margin-top: 8px;">
        <a href="https://github.com/SaranshAI13" target="_blank" style="text-decoration: none; color: #94A3B8; font-size: 12px; font-family: 'JetBrains Mono';">github.com/SaranshAI13 ↗</a>
    </div>
    """, unsafe_allow_html=True)

st.divider()

# Editable Title
new_title = st.text_input("Episode Title (Editable):", value=data.get("title", DEFAULT_EP01["title"]))
if new_title != data.get("title"):
    data["title"] = new_title

# --- 4 Interactive Leaf Workstations ---
leaf1, leaf2, leaf3, leaf4 = st.tabs([
    "📰 Leaf 1: News & Facts Dossier",
    "🎙️ Leaf 2: Master Audio Script",
    "🖼️ Leaf 3: Visuals & Photos Board",
    "🎞️ Leaf 4: Scene Timeline Sequence"
])

# LEAF 1: News & Facts
with leaf1:
    st.subheader("📰 Verified Quantitative Dossier")
    st.caption("Edit facts, dates, and numbers directly. Click 'Save Dossier' to persist.")
    
    col_m1, col_m2, col_m3 = st.columns(3)
    with col_m1:
        fii_val = st.text_input("FII Net Dump (Oct 2024)", value=data.get("fii_stat", DEFAULT_EP01["fii_stat"]))
    with col_m2:
        dii_val = st.text_input("DII Absorption (Oct 2024)", value=data.get("dii_stat", DEFAULT_EP01["dii_stat"]))
    with col_m3:
        demat_val = st.text_input("Total Demat Accounts", value=data.get("demat_stat", DEFAULT_EP01["demat_stat"]))
        
    notes_val = st.text_area("Detailed Research Notes & Context", value=data.get("notes", DEFAULT_EP01["notes"]), height=220)
    
    if st.button("💾 Save Leaf 1 Changes", key="save_l1"):
        data["fii_stat"] = fii_val
        data["dii_stat"] = dii_val
        data["demat_stat"] = demat_val
        data["notes"] = notes_val
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
        st.success("Leaf 1 dossier updated and saved!")

# LEAF 2: Master Script
with leaf2:
    st.subheader("🎙️ Master Audio Script (Hinglish)")
    st.caption("Edit your voiceover script here. Word counter and duration are calculated dynamically.")
    
    script_val = st.text_area("Script Content", value=data.get("script", DEFAULT_EP01["script"]), height=280)
    
    words = len(script_val.strip().split()) if script_val.strip() else 0
    est_sec = round((words / 140) * 60)
    
    col_s1, col_s2, col_s3 = st.columns([1, 1, 2])
    with col_s1:
        st.metric("Total Words", words)
    with col_s2:
        st.metric("Est. Reel Length", f"{est_sec} sec")
    with col_s3:
        st.download_button(
            label="📥 Download Script as .TXT",
            data=script_val,
            file_name="EP01_FII_vs_DII_Script.txt",
            mime="text/plain"
        )
        
    if st.button("💾 Save Script Changes", key="save_l2"):
        data["script"] = script_val
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
        st.success("Script updated and saved!")

# LEAF 3: Visuals & Photos
with leaf3:
    st.subheader("🖼️ Visual Media & Photo Board")
    st.caption("Upload your own photos, charts, or screenshots.")
    
    uploaded_files = st.file_uploader("Upload photos/charts (PNG, JPG, WebP)", type=["png", "jpg", "jpeg", "webp"], accept_multiple_files=True)
    if uploaded_files:
        st.write(f"**Uploaded {len(uploaded_files)} visual asset(s):**")
        img_cols = st.columns(min(len(uploaded_files), 3))
        for idx, file in enumerate(uploaded_files):
            with img_cols[idx % 3]:
                st.image(file, caption=file.name, use_container_width=True)
                
    st.divider()
    cues_val = st.text_area("B-Roll / Chart Search Cues", value=data.get("media_cues", DEFAULT_EP01["media_cues"]), height=140)
    if st.button("💾 Save Visual Cues", key="save_l3"):
        data["media_cues"] = cues_val
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
        st.success("Visual board updated!")

# LEAF 4: Timeline Sequence
with leaf4:
    st.subheader("🎞️ Scene-by-Scene Timeline Sequence")
    st.markdown("""
    | Scene | Time | Focus | Visual Action | Dialogue / Voiceover Cue |
    | :--- | :--- | :--- | :--- | :--- |
    | **#1** | `00:00 - 00:08` | **The Hook** | Red flash ticker -₹1,14,445 Cr, Stormy Wall Street Bull | *Wall Street ne ek lakh chaudah hazaar crore nikaal liye...* |
    | **#2** | `00:08 - 00:25` | **Historical Trap** | 2008 Lehman collapse archives, falling market chart | *Hisaab se market ko 20-25% crash hona tha...* |
    | **#3** | `00:25 - 00:50` | **The SIP Fortress** | Green bar surge ₹1,07,251 Cr, middle-class saving montage | *Lekin is baar Bharat ki monthly SIPs ne absorb kar liya...* |
    | **#4** | `00:50 - 01:12` | **Demographic Boom** | Demat growth curve (4 Cr to 18 Cr accounts) | *2020 mein sirf chaar crore log the...* |
    | **#5** | `01:12 - 01:25` | **The Outro** | The Big Picture gold logo, follow prompt | *This is The Big Picture, follow karo...* |
    """)
    st.info("Tip: CapCut Desktop mein audio drop karke timeline ke hisaab se photos aur charts cut karo.")
