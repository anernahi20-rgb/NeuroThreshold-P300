import sys
import time
import os
import json

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

SLIDES = [
    {
        "title": "⚡ NeuroThreshold-P300: Cognitive Feedback & Proficiency AI",
        "subtitle": "Cognitive Science & Event-Related Potential (ERP) Architecture",
        "bullets": [
            "• Crosslinguistic Awareness: Maps syntactic/semantic overlap between L1 and L2.",
            "• Threshold Hypothesis: Gates advanced cognitive reasoning based on L2 proficiency.",
            "• Feedback-Locked P300: Simulates neural error update pulses for instant memory rewiring.",
            "• Zero OCR/image or sleep fluff—pure high-precision linguistic intelligence."
        ]
    },
    {
        "title": "🏛️ 1. System Architecture Diagram",
        "subtitle": "From L1 Native Thought to P300 Neural Memory Rewiring",
        "bullets": [
            "+---------------------------------------------------------------------------------------+",
            "|                                  USER INPUT ANALYSIS                                  |",
            "|                        (L1 Native Thought + L2 Attempted Input)                       |",
            "+---------------------------------------------------------------------------------------+",
            "                                           |                                             ",
            "                                           v                                             ",
            "+---------------------------------------------------------------------------------------+",
            "|                       CROSSLINGUISTIC AWARENESS MODULE (L1 <-> L2)                    |",
            "|  - Maps syntactic/semantic overlap between L1 (Hindi) and L2 (English)                |",
            "|  - Identifies positive transfers and isolates negative transfer errors                |",
            "+---------------------------------------------------------------------------------------+",
            "                                           |                                             ",
            "                                           v                                             ",
            "+---------------------------------------------------------------------------------------+",
            "|                         THRESHOLD HYPOTHESIS PROFICIENCY GATE                         |",
            "|  - Evaluates current L2 proficiency score (0 - 100 Baseline Threshold)               |",
            "|  - Gate Open (>Threshold): Unlocks advanced creative & complex cognitive tasks        |",
            "|  - Gate Closed (<Threshold): Enforces foundational reinforcement mode                  |",
            "+---------------------------------------------------------------------------------------+",
            "                                           |                                             ",
            "                                           v                                             ",
            "+---------------------------------------------------------------------------------------+",
            "|                         FEEDBACK-LOCKED P300 MEMORY PULSE ENGINE                       |",
            "|  - Triggers a simulated 'P300 Memory Amplitude Pulse' on error detection              |",
            "|  - Forces immediate state correction & logs rule update to persistent memory          |",
            "+---------------------------------------------------------------------------------------+"
        ]
    },
    {
        "title": "🌐 2. Pillar 1: Crosslinguistic Awareness Module",
        "subtitle": "L1 <-> L2 Structural Mapping",
        "bullets": [
            "• Compares L1 native thought structure with L2 target utterances.",
            "• Reinforces positive transfers (predicate-subject coherence, sub-clauses).",
            "• Isolates negative transfers (stative verb overextension, redundant prepositions)."
        ]
    },
    {
        "title": "🚪 3. Pillar 2: Threshold Hypothesis Gating",
        "subtitle": "Cummins' Linguistic Threshold Index",
        "bullets": [
            "• Computes an explicit L2 Proficiency Index (0 to 100%).",
            "• Gate Open (>65%): Unlocks advanced abstract discourse & metacognitive reasoning.",
            "• Gate Closed (<65%): Enforces foundational scaffolding to prevent cognitive overload."
        ]
    },
    {
        "title": "⚡ 4. Pillar 3: Feedback-Locked P300 Memory Pulse",
        "subtitle": "Simulated Event-Related Potential (ERP)",
        "bullets": [
            "• On error detection, fires high-amplitude P300 spike (14.5 µV at 325 ms).",
            "• Generates time-series waveform data representing biological ERP response.",
            "• Overwrites erroneous neural pathways and commits corrected rule to memory."
        ]
    },
    {
        "title": "🚀 5. Technical System Structure & Files",
        "subtitle": "Production-Ready Architecture",
        "bullets": [
            "• app.py                         : Complete Interactive Streamlit Web Dashboard",
            "• crosslinguistic_mapper.py      : L1 <-> L2 Structural & Transfer Mapping",
            "• threshold_hypothesis_gate.py   : Cummins' Threshold Gating & Routing Engine",
            "• p300_pulse_engine.py           : ERP P300 Waveform & Memory Rewiring Engine",
            "• neurothreshold_orchestrator.py : Central Cognitive Architecture Orchestrator",
            "• openrouter_client.py           : OpenRouter LLM API Client (google/gemma-4-31b-it:free)"
        ]
    }
]

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def render_slide(index):
    clear_screen()
    slide = SLIDES[index]
    print("=" * 75)
    print(f" SLIDE [{index + 1}/{len(SLIDES)}] : {slide['title']}")
    print("=" * 75)
    print(f"\n  📌 {slide['subtitle']}\n")
    print("-" * 75)
    for bullet in slide["bullets"]:
        print(f"  {bullet}")
    print("-" * 75)
    print("\n  [N] Next Slide  |  [P] Previous Slide  |  [D] Demo Cognitive Feedback  |  [Q] Quit Presentation")

def run_presentation():
    current_idx = 0
    while True:
        render_slide(current_idx)
        choice = input("\nSelect Action [N/P/D/Q]: ").strip().lower()
        if choice == 'n' or choice == '':
            if current_idx < len(SLIDES) - 1:
                current_idx += 1
        elif choice == 'p':
            if current_idx > 0:
                current_idx -= 1
        elif choice == 'd':
            clear_screen()
            print("=== Launching Live NeuroThreshold-P300 Demo ===")
            from neurothreshold_orchestrator import NeuroThresholdOrchestrator
            try:
                orch = NeuroThresholdOrchestrator()
                res = orch.process_linguistic_input(
                    l1_thought="मुझे सब कुछ अच्छी तरह से मालूम है।",
                    l2_attempt="I am knowing everything very well."
                )
                print(f"\nExecution Latency: {res['latency_ms']} ms")
                print(f"Transfer Quality: {res['crosslinguistic_awareness']['transfer_quality_score']}%")
                print(f"L2 Proficiency Index: {res['threshold_hypothesis']['l2_proficiency_index']}%")
                print(f"Gate Status: {res['threshold_hypothesis']['cognitive_gate_status']}")
                print(f"P300 Peak Amplitude: {res['feedback_locked_p300']['p300_amplitude_uV']} uV")
                print(f"Memory Verdict: {res['feedback_locked_p300']['rewiring_verdict']}")
                print(f"\nStructured JSON Output:\n{res['llm_cognitive_output']['json_payload']}")
            except Exception as e:
                print(f"Error launching demo: {e}")
            input("\nPress Enter to return to presentation...")
        elif choice == 'q':
            print("\nExiting Presentation. Thank you for exploring NeuroThreshold-P300!")
            break

if __name__ == "__main__":
    run_presentation()
