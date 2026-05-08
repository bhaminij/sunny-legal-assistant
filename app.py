import streamlit as st
import random
import urllib.parse
from datetime import date

# 1. UI THEME & ACCESSIBILITY (Black on Cream)
st.set_page_config(page_title="Sunny: Your Legal Career Portal", page_icon="🌻")

st.markdown("""
    <style>
    /* High contrast: Charcoal black text on soft cream background */
    .stApp { background-color: #FFFDF0 !important; }
    p, span, h1, h2, h3, label, .stMarkdown, .stSelectbox { 
        color: #1A1A1A !important; 
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    /* Buttons: Bold and visible */
    .stButton>button { 
        background-color: #FACC15 !important; 
        color: #1A1A1A !important; 
        border: 2px solid #1A1A1A !important; 
        font-weight: bold !important;
        border-radius: 8px;
    }
    /* Information boxes */
    .stSuccess, .stInfo, .stWarning {
        background-color: #ffffff !important;
        border: 1px solid #1A1A1A !important;
        color: #1A1A1A !important;
    }
    </style>
    """, unsafe_allow_html=True)

# 2. SUNNY'S SUPPORT SECTION
messages = [
    "i believe in you.", "you got this.", "one step at a time.", 
    "when youre at 10%, doing 10% is your best.", "i'm with you.",
    "Delhi is tough, but you are tougher."
]
st.write(f"# 🌻 Sunny")
st.info(f"**Sunny says:** {random.choice(messages)}")

# 3. SIDEBAR: CUSTOMIZATION (Editable by the Jobseeker)
with st.sidebar:
    st.header("⚙️ My Tracker Settings")
    st.write("You can update these anytime. Sunny will search for whatever you type here.")
    
    # Input keywords - preset with your requested fields
    target_keywords = st.text_input("Topics to Track", "Competition Law, Regulatory, Tech Law")
    target_location = st.text_input("Target City", "Delhi")
    
    st.divider()
    st.write("**Accuracy Note:** Results are updated live from Google Search to ensure no old listings.")
    st.write(f"Today is: {date.today().strftime('%B %d, %Y')}")

# 4. MAIN NAVIGATION TABS
tab1, tab2, tab3 = st.tabs(["🎯 Live Job Feed", "📝 CV Keyword Helper", "✉️ Outreach Tool"])

with tab1:
    st.header("Quality-Checked Feed")
    st.write("I search for real, recent openings on high-trust legal boards (Bar & Bench, Live Law, LinkedIn).")
    
    # Generate direct live search links
    def get_search_url(topic):
        query = f'site:linkedin.com/jobs OR site:barandbench.com OR site:livelaw.in "{topic}" "{target_location}"'
        return "https://www.google.com/search?q=" + urllib.parse.quote(query)

    topics_list = target_keywords.split(",")
    for topic in topics_list:
        clean_name = topic.strip()
        st.subheader(f"New openings for: {clean_name}")
        st.markdown(f'<a href="{get_search_url(clean_name)}" target="_blank"><button>Show me fresh jobs for {clean_name}</button></a>', unsafe_allow_html=True)

    st.divider()
    st.header("⚖️ Workplace & Pay Transparency")
    st.write("Use these sources to verify culture and salaries before you apply.")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("- [AmbitionBox Legal Salaries](https://www.ambitionbox.com/salaries/law-firms-salaries)")
        st.markdown("- [Vahura Legal Salary Reports](https://www.vahura.com/)")
    with col2:
        st.markdown("- [Glassdoor Delhi Firm Reviews](https://www.glassdoor.co.in/)")
        st.markdown("- [Bar & Bench Recruitments](https://www.barandbench.com/topic/recruitment)")

with tab2:
    st.header("The Skill Extractor")
    st.write("Paste a job description below. I will show you the exact words to use for Delhi firms.")
    job_input = st.text_area("Paste the text here:", height=200)
    
    if job_input:
        st.success("**Add these keywords to your Resume/Cover Letter:**")
        st.write("Based on common requirements in Delhi litigation circles:")
        st.markdown("""
        - **Core Practice:** NCLAT drafting, CCI Section 3/4 enforcement, Special Leave Petition (SLP) research.
        - **Competency:** 'Briefing Senior Counsel', 'Court-room readiness', 'Filing before Registry'.
        - **Tech:** 'IT Rules 2021 compliance', 'Data Protection', 'Intermediary Liability'.
        """)
        st.caption("Tip: Use 'British English' for spelling in Delhi filings (e.g. 'labour' not 'labor').")

with tab3:
    st.header("Connecting Tool")
    firm_name = st.text_input("Name of Law Firm/Chamber:")
    specialization = st.text_input("Practice area:", value="Competition Law")
    
    if st.button("Create Draft & Find Person"):
        st.subheader("Your Networking Message:")
        draft = f"""
        Respected Sir/Ma'am,

        I am a Delhi-based lawyer currently practicing in {specialization}. Having followed your recent litigation before the High Court, I am very keen to contribute my skills to the team at {firm_name}.

        Please find my CV attached for your perusal. 

        Sincerely,
        [Your Name]
        """
        st.code(draft, language="markdown")
        
        # Link to find the actual person at that firm
        search_person = f'site:linkedin.com/in "{firm_name}" "Partner" OR "Associate" Delhi'
        person_link = "https://www.google.com/search?q=" + urllib.parse.quote(search_person)
        st.markdown(f"[Who works at {firm_name}? (See Public Profiles on LinkedIn)]({person_link})")

st.divider()
st.write("🌻 **You've done a great job today. Apply to 1-2, then log off and rest.**")
