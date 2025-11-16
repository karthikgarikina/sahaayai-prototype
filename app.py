import textwrap
import streamlit as st

# ---------- Helper functions ----------

def wrap(text):
    return "\n".join(textwrap.wrap(text, width=90))


def classify_domain_from_text(user_text):
    text = user_text.lower()

    if any(word in text for word in ["fever", "doctor", "medicine", "hospital", "health"]):
        return 1  # Health
    if any(word in text for word in ["school", "college", "exam", "study", "learn", "scholarship"]):
        return 2  # Education
    if any(word in text for word in ["rain", "crop", "farmer", "weather", "flood", "climate", "heat"]):
        return 3  # Climate
    if any(word in text for word in ["police", "abuse", "violence", "helpline", "harassment", "emergency"]):
        return 4  # Safety
    if any(word in text for word in ["scheme", "yojana", "subsidy", "pension", "ration", "government"]):
        return 5  # Govt Schemes

    return 1  # default


def respond_health(user_text):
    response = """
    🩺 **Health & Wellbeing – Suggested Next Steps**

    1. This demo cannot give medical advice, but here is a safe process:
       - If symptoms are severe (difficulty breathing, chest pain, heavy bleeding),
         go to the nearest hospital or emergency centre immediately.
       - For common issues (mild fever, cough, body pain):
         • Check temperature, drink clean water, rest.
         • Avoid self-medicating with unknown drugs.

    2. Try to contact:
       - Government health helpline (e.g., 104 / local health line).
       - Nearby Primary Health Centre (PHC) or community health worker.

    3. Keep a record:
       - Note symptoms, duration, and medicines already taken.
       - This helps the doctor decide the right treatment.

    > ⚠️ This is an educational prototype, **not** a replacement for a certified doctor.
    """
    return wrap(response)


def respond_education(user_text):
    response = """
    📚 **Education & Learning – Suggested Next Steps**

    1. Clarify your goal:
       - Are you preparing for school exams, college, skill training, or a job exam?

    2. Immediate action:
       - Identify one free or low-cost resource:
         • Government portals (SWAYAM, DIKSHA, state e-learning platforms).
         • Local library or community centre.
         • Ask a teacher or volunteer for guidance.

    3. For low-income students:
       - Check scholarships or fee waivers from:
         • State education department websites.
         • School/college administration.
         • Local NGOs.

    4. Simple plan:
       - Make a 7-day plan focusing on just 1–2 subjects.
       - Study 25–30 minutes at a time with short breaks.

    This prototype shows how SahaayAI can turn confusion into **clear next steps**.
    """
    return wrap(response)


def respond_climate(user_text):
    response = """
    🌱 **Climate & Livelihood – Suggested Next Steps**

    1. If you are a farmer or worker affected by weather:
       - Check the latest local forecast (IMD app/site or local advisories).
       - Avoid major decisions (sowing/harvest) on days with highly uncertain rain.

    2. Crop & livelihood support:
       - Visit the nearest agriculture officer / Krishi Vigyan Kendra if available.
       - Ask about crop insurance, drought/flood relief, and training programmes.

    3. Risk planning:
       - Identify your main risk (drought, flood, heat, price drop).
       - Short term: e.g., store grains, save water, temporary work options.
       - Long term: e.g., crop diversification, soil improvement.

    In a full version, SahaayAI would fetch **live local advisories**
    and explain them in simple language and local dialect.
    """
    return wrap(response)


def respond_safety(user_text):
    response = """
    🛡️ **Safety & Support – Suggested Next Steps**

    1. If you are in immediate danger:
       - Contact local emergency numbers (police, ambulance) right away.
       - Move to a safe, public place if possible.

    2. For abuse, harassment, or violence:
       - Speak to a trusted person (friend, family, teacher, community worker).
       - Use women/child helplines where available.

    3. Documentation:
       - If safe, keep a record of incidents (dates, messages, photos).
       - This may help authorities or support organisations later.

    4. Emotional support:
       - It is okay to ask for help.
       - Local NGOs, counsellors, or support groups can support you.

    This prototype only shows guidance structure; real deployments
    must use verified helplines and strong privacy protections.
    """
    return wrap(response)


def respond_schemes(user_text):
    response = """
    🏛️ **Government Schemes & Benefits – Suggested Next Steps**

    1. Identify your category:
       - Farmer, student, elderly, unemployed, person with disability, etc.

    2. Where to check:
       - Official state/central government portals.
       - Nearby Common Service Centre (CSC) or panchayat office.
       - Notice boards at schools, PHCs, or municipal offices.

    3. Keep documents ready:
       - Aadhaar, ID proof, income certificate, ration card (if applicable).
       - Bank account details for direct benefit transfer (DBT).

    4. Beware of fraud:
       - Never share OTP or bank PIN with anyone.
       - Prefer official websites and verified centres only.

    In a full system, SahaayAI could check **eligibility automatically**
    and explain “Yes/No” decisions in very simple language.
    """
    return wrap(response)


def handle_query(domain_choice, user_text):
    if domain_choice == 1:
        return respond_health(user_text)
    elif domain_choice == 2:
        return respond_education(user_text)
    elif domain_choice == 3:
        return respond_climate(user_text)
    elif domain_choice == 4:
        return respond_safety(user_text)
    elif domain_choice == 5:
        return respond_schemes(user_text)
    elif domain_choice == 6:
        detected = classify_domain_from_text(user_text)
        header = f"_(General Help → auto-routed to option {detected})_\n\n"
        return header + handle_query(detected, user_text)
    else:
        return "Sorry, I could not understand the option."


# ---------- Streamlit UI ----------

st.set_page_config(
    page_title="SahaayAI Prototype",
    page_icon="🤖",
    layout="wide"
)

# Simple custom styling
st.markdown("""
<style>
    .main {
        background-color: #f6f7fb;
    }
    .sahaay-card {
        background: white;
        padding: 1.2rem 1.5rem;
        border-radius: 0.8rem;
        box-shadow: 0 2px 8px rgba(0,0,0,0.05);
        border: 1px solid #e4e4e4;
    }
</style>
""", unsafe_allow_html=True)

st.title("🤖 SahaayAI – Social Impact Assistant (Prototype)")
st.caption("AI for Social Impact: Empowering Communities and Social Good")

col_left, col_right = st.columns([3, 2])

with col_right:
    st.markdown("### ℹ️ What this demo shows")
    st.write("""
    - Simple web interface suitable for low-literacy users (with future voice support).  
    - Menu-based selection for **health, education, climate, safety, schemes**.  
    - AI-like routing using keywords for the “General help” option.  
    - Clear, step-by-step guidance instead of technical jargon.
    """)
    st.markdown("### 🧩 Prototype Scope")
    st.write("""
    This is a **non-production prototype** to demonstrate concept, not real advice.
    No personal data is stored.
    """)

with col_left:
    st.subheader("Ask for Guidance")

    domain_label = st.selectbox(
        "Choose the area where you need support:",
        (
            "1. Health & Wellbeing",
            "2. Education & Learning",
            "3. Climate & Livelihood",
            "4. Safety & Support",
            "5. Government Schemes & Benefits",
            "6. General Help (auto-detect)"
        )
    )

    domain_choice = int(domain_label[0])

    user_text = st.text_area(
        "Describe your situation or question:",
        placeholder="Example: I am a farmer worried about heavy rain and crop damage...",
        height=130
    )

    col_btn1, col_btn2 = st.columns([1, 4])
    with col_btn1:
        submit = st.button("Get Guidance ✅")

    if submit:
        if not user_text.strip():
            st.warning("Please enter a short description of your situation.")
        else:
            response = handle_query(domain_choice, user_text)
            st.markdown("### 🧠 SahaayAI Suggestion")
            st.markdown('<div class="sahaay-card">', unsafe_allow_html=True)
            st.markdown(response)
            st.markdown('</div>', unsafe_allow_html=True)

st.markdown("---")
with st.expander("🔍 How this prototype could evolve into a full system"):
    st.write("""
    - **Voice & IVR**: Users call a phone number, speak in local language, and receive spoken guidance.  
    - **Offline packs**: Preloaded responses on edge devices for low-connectivity regions.  
    - **NGO/Government integration**: Verified helplines, scheme databases, and local partner workflows.  
    - **Multilingual**: Interfaces in multiple Indian languages and dialects with speech support.
    """)
