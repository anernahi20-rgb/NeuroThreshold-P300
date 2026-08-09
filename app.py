import streamlit as st
import time
import json
import numpy as np
from neurothreshold_orchestrator import NeuroThresholdOrchestrator

# Page Configuration
st.set_page_config(
    page_title="NeuroThreshold-P300 | Cognitive Feedback & Proficiency AI",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Styling & CSS
st.markdown("""
<style>
    .stApp {
        background-color: #070b16;
        color: #f8fafc;
    }
    .main-header {
        font-family: 'Outfit', sans-serif;
        font-size: 2.3rem;
        font-weight: 800;
        background: linear-gradient(135deg, #f59e0b, #ef4444, #8b5cf6, #3b82f6);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.25rem;
    }
    .card-box {
        background: rgba(15, 23, 42, 0.85);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 16px;
        padding: 1.5rem;
        margin-bottom: 1rem;
        box-shadow: 0 8px 25px rgba(0, 0, 0, 0.35);
    }
    .badge {
        padding: 0.25rem 0.65rem;
        border-radius: 12px;
        font-size: 0.75rem;
        font-weight: 700;
        text-transform: uppercase;
    }
    .badge-amber { background: rgba(245, 158, 11, 0.2); color: #f59e0b; }
    .badge-red { background: rgba(239, 68, 68, 0.2); color: #ef4444; }
    .badge-green { background: rgba(16, 185, 129, 0.2); color: #10b981; }
    .badge-blue { background: rgba(59, 130, 246, 0.2); color: #60a5fa; }
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def get_orchestrator():
    return NeuroThresholdOrchestrator()

orchestrator = get_orchestrator()

# Sidebar Navigation & Settings
st.sidebar.title("⚡ NeuroThreshold-P300")
st.sidebar.caption("Cognitive Feedback & Proficiency Gating AI")

sample_choice = st.sidebar.selectbox(
    "Select Cognitive Input Scenario",
    [
        "⚠️ Negative Transfer Error (Stative Verb Overextension)",
        "⚠️ Prepositional Redundancy (Postpositional Transfer)",
        "🌟 High-Proficiency Mastery (Threshold Gate Open)",
        "✍️ Custom Linguistic Sandbox"
    ]
)

if "Stative Verb" in sample_choice:
    default_l1 = "मुझे इस प्रोजेक्ट के बारे में सब कुछ अच्छी तरह से मालूम है।"
    default_l2 = "I am knowing everything about this project very well."
elif "Prepositional" in sample_choice:
    default_l1 = "हम कल मीटिंग में इस महत्वपूर्ण मुद्दे के बारे में चर्चा करेंगे।"
    default_l2 = "We will discuss about this critical issue in tomorrow's meeting."
elif "Mastery" in sample_choice:
    default_l1 = "जटिल समस्याओं को हल करने के लिए संज्ञानात्मक लचीलापन और निरंतर प्रयास आवश्यक हैं।"
    default_l2 = "Cognitive flexibility and relentless effort are indispensable for solving intricate challenges."
else:
    default_l1 = "वह बाजार से फल खरीद कर लाया।"
    default_l2 = "He bought fruits from the local market."

threshold_slider = st.sidebar.slider("Cognitive Baseline Threshold (%)", min_value=50.0, max_value=85.0, value=65.0, step=5.0)
orchestrator.threshold_gate.baseline_threshold = threshold_slider

# Main UI
st.markdown('<div class="main-header">⚡ NeuroThreshold-P300: Cognitive Feedback AI</div>', unsafe_allow_html=True)
st.caption("Crosslinguistic Awareness (L1-L2) • Cummins' Threshold Gating • Feedback-Locked P300 Wave Simulation")

c1, c2 = st.columns(2)
with c1:
    l1_input = st.text_area("🧠 L1 Native Thought / Context (Hindi/Source)", value=default_l1, height=100)
with c2:
    l2_input = st.text_area("🗣️ L2 Attempted Utterance / Input (English)", value=default_l2, height=100)

eval_btn = st.button("🚀 Process Cognitive Feedback & Fire P300 Pulse", type="primary", use_container_width=True)

if eval_btn:
    with st.spinner("Analyzing crosslinguistic transfer, gating proficiency, and simulating P300 neural spike..."):
        result = orchestrator.process_linguistic_input(l1_thought=l1_input, l2_attempt=l2_input)

        st.markdown("---")

        # Top Metric Indicators
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Execution Latency", f"{result['latency_ms']} ms")
        m1.markdown('<span class="badge badge-blue">Real-Time Evaluation</span>', unsafe_allow_html=True)

        m2.metric("L2 Proficiency Index", f"{result['threshold_hypothesis']['l2_proficiency_index']}%")
        if result['threshold_hypothesis']['gate_open']:
            m2.markdown('<span class="badge badge-green">Gate Open (Advanced)</span>', unsafe_allow_html=True)
        else:
            m2.markdown('<span class="badge badge-amber">Gate Closed (Foundational)</span>', unsafe_allow_html=True)

        m3.metric("Transfer Quality", f"{result['crosslinguistic_awareness']['transfer_quality_score']}%")
        if result['crosslinguistic_awareness']['negative_transfers_count'] > 0:
            m3.markdown(f'<span class="badge badge-red">{result["crosslinguistic_awareness"]["negative_transfers_count"]} Errors Detected</span>', unsafe_allow_html=True)
        else:
            m3.markdown('<span class="badge badge-green">Clean L1-L2 Transfer</span>', unsafe_allow_html=True)

        m4.metric("P300 Peak Amplitude", f"{result['feedback_locked_p300']['p300_amplitude_uV']} µV")
        m4.markdown(f'<span class="badge badge-amber">Latency: {result["feedback_locked_p300"]["p300_latency_ms"]} ms</span>', unsafe_allow_html=True)

        # 3 Pillar Architecture Columns
        st.subheader("🔬 Cognitive Architecture Breakdown")
        p1, p2, p3 = st.columns(3)

        with p1:
            st.markdown("""
            <div class="card-box">
                <h4>1. Crosslinguistic Awareness</h4>
                <p style="font-size:0.85rem; color:#94a3b8;">L1 <-> L2 Syntactic & Semantic Transfer Mapping.</p>
            </div>
            """, unsafe_allow_html=True)
            if result['crosslinguistic_awareness']['negative_transfers_detected']:
                st.error("⚠️ **Negative Transfer Discrepancy Found:**")
                for err in result['crosslinguistic_awareness']['negative_transfers_detected']:
                    st.markdown(f"• **Error**: `{err['matched_phrase']}`\n  *Correction*: `{err['neural_correction']}`")
            else:
                st.success("✅ Positive transfer aligned with target schemas.")
            st.json(result["crosslinguistic_awareness"])

        with p2:
            st.markdown("""
            <div class="card-box">
                <h4>2. Threshold Hypothesis Gate</h4>
                <p style="font-size:0.85rem; color:#94a3b8;">Cummins' Linguistic Threshold Gating (0-100%).</p>
            </div>
            """, unsafe_allow_html=True)
            st.progress(int(result['threshold_hypothesis']['l2_proficiency_index']))
            st.markdown(f"**Unlocked Pathway**: `{result['threshold_hypothesis']['unlocked_learning_mode']}`")
            st.json(result["threshold_hypothesis"])

        with p3:
            st.markdown("""
            <div class="card-box">
                <h4>3. Feedback-Locked P300 Pulse</h4>
                <p style="font-size:0.85rem; color:#94a3b8;">Simulated ERP P300 Neural Error Memory Update.</p>
            </div>
            """, unsafe_allow_html=True)
            # Render simulated ERP waveform chart
            wf_data = result['feedback_locked_p300']['waveform_data']
            st.line_chart({"Amplitude (µV)": wf_data["amplitude_uV"]})
            st.markdown(f"**Verdict**: `{result['feedback_locked_p300']['rewiring_verdict']}`")
            st.json(result["feedback_locked_p300"]["latest_pulse_log"])

        # Structured JSON Output
        st.subheader("💬 Structured JSON Cognitive Protocol")
        st.markdown(f"""
        <div class="card-box">
            <span class="badge badge-green">Model: {result['llm_cognitive_output']['model']}</span>
            <span class="badge badge-blue" style="margin-left:8px;">Reasoning Tokens: {result['llm_cognitive_output']['reasoning_tokens']}</span>
            <pre style="margin-top:1rem; color:#60a5fa; background:rgba(0,0,0,0.5); padding:1rem; border-radius:10px;">{result['llm_cognitive_output']['json_payload']}</pre>
        </div>
        """, unsafe_allow_html=True)
