import streamlit as st
import time

# ---- Page Config ----
st.set_page_config(
    page_title="Medical Expert System",
    page_icon="🩺",
    layout="centered"
)

# ---- Custom CSS ----
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:wght@300;400;500&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.main {
    background: #0a0f1e;
}

/* Override Streamlit's default background */
.stApp {
    background: linear-gradient(135deg, #0a0f1e 0%, #0d1b2a 50%, #0a0f1e 100%);
}

/* Hero Header */
.hero-header {
    text-align: center;
    padding: 2.5rem 1rem 1.5rem;
}

.hero-title {
    font-family: 'Syne', sans-serif;
    font-size: 2.8rem;
    font-weight: 800;
    color: #ffffff;
    letter-spacing: -1px;
    line-height: 1.1;
    margin-bottom: 0.4rem;
}

.hero-title span {
    color: #00e5ff;
}

.hero-sub {
    font-family: 'DM Sans', sans-serif;
    font-size: 1rem;
    color: #8892a4;
    font-weight: 300;
    letter-spacing: 0.5px;
}

/* Divider */
.divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, #00e5ff33, transparent);
    margin: 1.5rem 0;
}

/* Section Title */
.section-title {
    font-family: 'Syne', sans-serif;
    font-size: 1rem;
    font-weight: 700;
    color: #00e5ff;
    letter-spacing: 3px;
    text-transform: uppercase;
    margin-bottom: 1.2rem;
}

/* Symptom Card */
.symptom-card {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 12px;
    padding: 1rem 1.2rem;
    margin-bottom: 0.6rem;
    transition: border-color 0.2s;
}

/* Result Box */
.result-box {
    border-radius: 16px;
    padding: 1.8rem;
    margin: 1rem 0;
    text-align: center;
}

.result-box.high {
    background: rgba(255, 75, 75, 0.1);
    border: 1px solid rgba(255, 75, 75, 0.4);
}

.result-box.medium {
    background: rgba(0, 229, 255, 0.07);
    border: 1px solid rgba(0, 229, 255, 0.3);
}

.result-box.none {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.1);
}

.result-disease {
    font-family: 'Syne', sans-serif;
    font-size: 2rem;
    font-weight: 800;
    margin-bottom: 0.3rem;
}

.result-box.high  .result-disease { color: #ff4b4b; }
.result-box.medium .result-disease { color: #00e5ff; }
.result-box.none  .result-disease { color: #8892a4; }

.result-match {
    font-size: 1rem;
    color: #8892a4;
    margin-bottom: 0.8rem;
}

.result-advice {
    font-size: 0.9rem;
    color: #cdd6e0;
    background: rgba(255,255,255,0.05);
    border-radius: 8px;
    padding: 0.6rem 1rem;
    display: inline-block;
}

/* Score bar row */
.score-row {
    display: flex;
    align-items: center;
    margin-bottom: 0.7rem;
    gap: 10px;
}

.score-label {
    font-family: 'DM Sans', sans-serif;
    font-size: 0.82rem;
    color: #cdd6e0;
    width: 170px;
    flex-shrink: 0;
}

.score-bar-bg {
    flex: 1;
    background: rgba(255,255,255,0.06);
    border-radius: 99px;
    height: 8px;
    overflow: hidden;
}

.score-bar-fill {
    height: 100%;
    border-radius: 99px;
    background: linear-gradient(90deg, #005f73, #00e5ff);
}

.score-pct {
    font-family: 'Syne', sans-serif;
    font-size: 0.78rem;
    color: #00e5ff;
    width: 38px;
    text-align: right;
    flex-shrink: 0;
}

/* Disclaimer */
.disclaimer {
    background: rgba(255, 193, 7, 0.07);
    border: 1px solid rgba(255, 193, 7, 0.25);
    border-radius: 10px;
    padding: 0.8rem 1.2rem;
    color: #ffc107;
    font-size: 0.82rem;
    margin-top: 1.2rem;
    text-align: center;
}

/* Checkbox override */
.stCheckbox > label {
    color: #cdd6e0 !important;
    font-size: 0.95rem;
}

/* Button style */
.stButton > button {
    background: linear-gradient(135deg, #00b4d8, #00e5ff) !important;
    color: #0a0f1e !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    font-size: 1rem !important;
    letter-spacing: 1px !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.65rem 2.5rem !important;
    transition: opacity 0.2s !important;
    width: 100%;
}

.stButton > button:hover {
    opacity: 0.85 !important;
}

/* Reset button */
.stButton.reset > button {
    background: rgba(255,255,255,0.06) !important;
    color: #8892a4 !important;
    font-size: 0.85rem !important;
}
</style>
""", unsafe_allow_html=True)


# ---- KNOWLEDGE BASE (same as original) ----
KNOWLEDGE_BASE = {
    "Common Cold":      ["cough", "runny_nose", "sneezing", "sore_throat", "mild_fever"],
    "Influenza (Flu)":  ["high_fever", "chills", "body_ache", "headache", "fatigue"],
    "COVID-19":         ["fever", "dry_cough", "loss_of_taste_or_smell", "difficulty_breathing", "tiredness"],
    "Food Poisoning":   ["nausea", "vomiting", "diarrhea", "abdominal_pain", "mild_fever"],
    "Dengue":           ["high_fever", "severe_headache", "pain_behind_eyes", "joint_pain", "skin_rash"]
}

def get_all_unique_symptoms():
    all_symptoms = set()
    for symptoms in KNOWLEDGE_BASE.values():
        all_symptoms.update(symptoms)
    return sorted(list(all_symptoms))

def diagnose(patient_symptoms):
    diagnosis_scores = {}
    for disease, disease_symptoms in KNOWLEDGE_BASE.items():
        matched = sum(1 for sym in patient_symptoms if sym in disease_symptoms)
        total   = len(disease_symptoms)
        score   = (matched / total) * 100
        diagnosis_scores[disease] = round(score, 1)
    likely_disease = max(diagnosis_scores, key=diagnosis_scores.get)
    max_score      = diagnosis_scores[likely_disease]
    return likely_disease, max_score, diagnosis_scores


# ---- SESSION STATE ----
if "diagnosed" not in st.session_state:
    st.session_state.diagnosed = False
if "selected_symptoms" not in st.session_state:
    st.session_state.selected_symptoms = []


# ---- HERO HEADER ----
st.markdown("""
<div class="hero-header">
    <div class="hero-title">Medical <span>Expert</span> System</div>
    <div class="hero-sub">AI-powered preliminary symptom analysis · Forward Chaining Inference</div>
</div>
<div class="divider"></div>
""", unsafe_allow_html=True)


# ---- SYMPTOM CHECKLIST ----
if not st.session_state.diagnosed:
    st.markdown('<div class="section-title">Select Your Symptoms</div>', unsafe_allow_html=True)

    all_symptoms = get_all_unique_symptoms()
    selected = []

    cols = st.columns(2)
    for i, symptom in enumerate(all_symptoms):
        label = symptom.replace("_", " ").title()
        with cols[i % 2]:
            if st.checkbox(f"  {label}", key=symptom):
                selected.append(symptom)

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button("🔍  ANALYSE SYMPTOMS"):
        st.session_state.selected_symptoms = selected
        st.session_state.diagnosed = True
        with st.spinner("Running inference engine..."):
            time.sleep(1.2)
        st.rerun()


# ---- RESULTS ----
else:
    patient_symptoms = st.session_state.selected_symptoms
    likely_disease, max_score, all_scores = diagnose(patient_symptoms)

    # Determine severity class
    if max_score == 0:
        box_class = "none"
        advice = "No matching disease found. Please consult a doctor if you feel unwell."
        emoji = "🩻"
    elif max_score >= 60:
        box_class = "high"
        advice = "⚠️ Please seek medical attention immediately."
        emoji = "🚨"
    else:
        box_class = "medium"
        advice = "Rest and stay hydrated. Consult a doctor if symptoms worsen."
        emoji = "💊"

    # Symptoms reported
    if patient_symptoms:
        sym_text = ", ".join([s.replace("_", " ").title() for s in patient_symptoms])
    else:
        sym_text = "None selected"

    st.markdown(f'<div class="section-title">Diagnosis Report</div>', unsafe_allow_html=True)

    # Result box
    st.markdown(f"""
    <div class="result-box {box_class}">
        <div style="font-size:2.4rem; margin-bottom:0.4rem">{emoji}</div>
        <div class="result-disease">{likely_disease if max_score > 0 else "No Match"}</div>
        <div class="result-match">Symptom Match Score: <strong>{max_score:.1f}%</strong></div>
        <div class="result-advice">{advice}</div>
    </div>
    """, unsafe_allow_html=True)

    # Reported symptoms
    st.markdown(f"""
    <div style="font-size:0.82rem; color:#8892a4; margin: 0.5rem 0 1.5rem;">
        <strong style="color:#cdd6e0;">Symptoms reported:</strong> {sym_text}
    </div>
    """, unsafe_allow_html=True)

    # Score breakdown
    st.markdown('<div class="section-title">Match Scores — All Diseases</div>', unsafe_allow_html=True)

    sorted_scores = sorted(all_scores.items(), key=lambda x: x[1], reverse=True)
    bars_html = ""
    for disease, score in sorted_scores:
        fill_pct = score
        bars_html += f"""
        <div class="score-row">
            <div class="score-label">{disease}</div>
            <div class="score-bar-bg">
                <div class="score-bar-fill" style="width:{fill_pct}%"></div>
            </div>
            <div class="score-pct">{score:.1f}%</div>
        </div>
        """
    st.markdown(bars_html, unsafe_allow_html=True)

    # Disclaimer
    st.markdown("""
    <div class="disclaimer">
        ⚠️ This is a preliminary AI-based diagnosis for educational purposes only.<br>
        Always consult a certified medical professional for accurate diagnosis and treatment.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button("↩  Check Again"):
        st.session_state.diagnosed = False
        st.session_state.selected_symptoms = []
        st.rerun()