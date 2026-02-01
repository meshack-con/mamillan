import streamlit as st
import streamlit.components.v1 as components
import google.generativeai as genai
from datetime import datetime, timedelta
import time

# ==========================================
# 1. SETUP & THEME (HIGH VISIBILITY)
# ==========================================
st.set_page_config(page_title="Valeliana Care Hub", layout="wide")

# API Key
API_KEY = "AIzaSyCBm-Sb_uiWNZOy_re1fDIxPnm61aN30Ck"
genai.configure(api_key=API_KEY)

st.markdown(f"""
    <style>
        .stApp {{ 
            background: linear-gradient(135deg, #FFB6C1 0%, #E6E6FA 100%); 
        }}
        .main-card {{
            background-color: rgba(255, 255, 255, 0.95);
            padding: 30px; 
            border-radius: 20px;
            box-shadow: 0 10px 25px rgba(0,0,0,0.1); 
            color: #1a1a1a; 
            border: 1px solid #DDA0DD;
        }}
        h1, h2, h3, h4 {{ 
            color: #4B0082 !important; 
            font-weight: 800 !important;
        }}
        label {{
            color: #4B0082 !important;
            font-weight: 600 !important;
        }}
        .stButton>button {{ 
            background-color: #8A2BE2; 
            color: white !important; 
            border-radius: 12px; 
            font-weight: bold;
        }}
    </style>
    """, unsafe_allow_html=True)

# ==========================================
# 2. LOGIC & DATA
# ==========================================
st.title("🌸 Valeliana Care: Cycle & Wellness")

with st.sidebar:
    st.header("⚙️ Settings")
    last_period = st.date_input("Last period start date:", datetime(2026, 1, 15))
    cycle_days = st.slider("Cycle Length", 21, 35, 28)
    st.divider()
    st.write("Visibility Mode: High Contrast")

today = datetime.now().date()
next_period = last_period + timedelta(days=cycle_days)
days_until = (next_period - today).days

# ==========================================
# 3. DASHBOARD UI
# ==========================================
col1, col2 = st.columns([1, 1.5])

with col1:
    st.markdown('<div class="main-card">', unsafe_allow_html=True)
    st.subheader("📅 Live Status")
    
    if days_until == 1:
        st.warning("⚠️ **ALERT:** Period starts tomorrow! Leg pain might occur today. Please rest.")
    elif days_until == 0:
        st.error("❗ **ACTION:** Today is the day! Valeliana, have you started?")
        c1, c2 = st.columns(2)
        if c1.button("✅ YES"): st.success("Confirmed!")
        if c2.button("❌ NO"): st.info("Monitoring...")
    elif days_until < 0:
        st.info(f"Flow Day: {abs(days_until) + 1}")
    else:
        st.success(f"**{days_until} Days Remaining**")
    
    st.markdown(f"**Expected Date:** {next_period.strftime('%d %B, %Y')}")
    st.markdown('</div>', unsafe_allow_html=True)

    st.write("---")
    st.markdown("### 🧬 Cycle Knowledge")
    st.write("Understand the four phases of your cycle to manage symptoms like leg pain.")
    # Image tag moved to prose area below the code to prevent SyntaxError

with col2:
    st.markdown('<div class="main-card">', unsafe_allow_html=True)
    st.subheader("🎭 Wellness Tracker")
    mood = st.select_slider("How is your mood today?", options=["Tired", "Anxious", "Neutral", "Happy", "Energetic"])
    water = st.slider("Water Intake (Glasses)", 0, 12, 6)
    st.progress(water/12)
    
    st.divider()
    st.subheader("🤖 AI Health Report")
    if st.button("Ask AI for Advice"):
        with st.spinner("Analyzing..."):
            try:
                available_models = [m.name for m in genai.list_models() if 'generateContent' in m.supported_generation_methods]
                model_name = next((m for m in available_models if 'flash' in m), available_models[0])
                model = genai.GenerativeModel(model_name)
                
                prompt = f"User Valeliana. Days to period {days_until}. Mood {mood}. Water {water}. Give 3 health tips in English."
                response = model.generate_content(prompt)
                st.info(response.text)
            except Exception as e:
                st.error("AI is temporarily busy. Please wait 60s.")
    st.markdown('</div>', unsafe_allow_html=True)