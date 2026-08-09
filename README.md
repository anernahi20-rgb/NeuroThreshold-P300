# ⚡ NeuroThreshold-P300: Cognitive Feedback & Proficiency AI

[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![Streamlit App](https://img.shields.io/badge/Streamlit-Dashboard-orange.svg)](https://streamlit.io/)
[![OpenRouter API](https://img.shields.io/badge/OpenRouter-Gemma--4--31B--IT-orange.svg)](https://openrouter.ai/)

An advanced Cognitive Feedback & Proficiency AI Engine implementing **Crosslinguistic Awareness (L1-L2 Mapping)**, **Cummins' Threshold Hypothesis Gating**, and **Feedback-Locked Event-Related Potential (ERP) P300 Neural Memory Rewiring**.

---

## 🏛️ System Architecture Diagram

```
+---------------------------------------------------------------------------------------+
|                                  USER INPUT ANALYSIS                                  |
|                        (L1 Native Thought + L2 Attempted Input)                       |
+---------------------------------------------------------------------------------------+
                                           |
                                           v
+---------------------------------------------------------------------------------------+
|                       CROSSLINGUISTIC AWARENESS MODULE (L1 <-> L2)                    |
|                                                                                       |
|  - Maps syntactic/semantic overlap between L1 (Hindi) and L2 (English)                |
|  - Identifies positive transfers and isolates negative transfer errors                |
+---------------------------------------------------------------------------------------+
                                           |
                                           v
+---------------------------------------------------------------------------------------+
|                         THRESHOLD HYPOTHESIS PROFICIENCY GATE                         |
|                                                                                       |
|  - Evaluates current L2 proficiency score (0 - 100 Baseline Threshold)               |
|  - Gate Open (>Threshold): Unlocks advanced creative & complex cognitive tasks        |
|  - Gate Closed (<Threshold): Enforces foundational reinforcement mode                  |
+---------------------------------------------------------------------------------------+
                                           |
                                           v
+---------------------------------------------------------------------------------------+
|                         FEEDBACK-LOCKED P300 MEMORY PULSE ENGINE                       |
|                                                                                       |
|  - Triggers a simulated "P300 Memory Amplitude Pulse" on error detection              |
|  - Forces immediate state correction & logs rule update to persistent memory          |
+---------------------------------------------------------------------------------------+
```

---

## ⚡ Cognitive Processing Code Snippet

```python
from neurothreshold_orchestrator import NeuroThresholdOrchestrator

orchestrator = NeuroThresholdOrchestrator()
result = orchestrator.process_linguistic_input(
    l1_thought="मुझे सब कुछ अच्छी तरह से मालूम है।",
    l2_attempt="I am knowing everything very well."
)

print("Transfer Quality:", result["crosslinguistic_awareness"]["transfer_quality_score"], "%")
print("Proficiency Index:", result["threshold_hypothesis"]["l2_proficiency_index"], "%")
print("Gate Status:", result["threshold_hypothesis"]["cognitive_gate_status"])
print("P300 Amplitude:", result["feedback_locked_p300"]["p300_amplitude_uV"], "µV")
print("Memory Verdict:", result["feedback_locked_p300"]["rewiring_verdict"])
```

---

## 📂 Repository Structure

```
NeuroThreshold-P300/
├── app.py                         # Complete Interactive Streamlit Web Dashboard
├── crosslinguistic_mapper.py      # L1 <-> L2 Structural & Transfer Mapping
├── threshold_hypothesis_gate.py   # Cummins' Threshold Gating & Routing Engine
├── p300_pulse_engine.py           # ERP P300 Waveform & Memory Rewiring Engine
├── neurothreshold_orchestrator.py # Central Cognitive Architecture Orchestrator
├── openrouter_client.py           # OpenRouter LLM API Client (google/gemma-4-31b-it:free)
├── presentation.py                # Interactive Python Console Presentation Runner
├── PRESENTATION.md                # Full Technical Presentation & Slide Deck
├── test_neurothreshold_p300.py    # Automated Unit Test Suite
├── verify_live.py                 # Live OpenRouter API Verification Script
├── .env.example                   # Environment Configuration Template
└── requirements.txt               # Dependencies
```

---

## 🚀 Quick Start Guide

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure API Key
Create a `.env` file in the root directory:
```env
OPENROUTER_API_KEY=sk-or-v1-your_openrouter_api_key_here
OPENROUTER_MODEL=google/gemma-4-31b-it:free
```

### 3. Launch Interactive Streamlit Web Dashboard
```bash
streamlit run app.py
```

### 4. Run Interactive Console Presentation
```bash
python presentation.py
```

### 5. Run Automated Tests
```bash
python test_neurothreshold_p300.py
```
