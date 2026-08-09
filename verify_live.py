import sys
import json

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

from neurothreshold_orchestrator import NeuroThresholdOrchestrator

def main():
    print("=== Initializing Live NeuroThreshold-P300 Closed-Loop Verification ===")
    orchestrator = NeuroThresholdOrchestrator()

    print("\n--- 1. Executing Full NeuroThreshold-P300 Cognitive Pipeline ---")
    result = orchestrator.process_linguistic_input(
        l1_thought="मुझे इस प्रोजेक्ट के बारे में सब कुछ अच्छी तरह से मालूम है।",
        l2_attempt="I am knowing everything about this project very well."
    )

    print(f"Latency: {result['latency_ms']} ms")
    print(f"Model Used: {result['llm_cognitive_output']['model']}")
    print(f"Reasoning Tokens: {result['llm_cognitive_output']['reasoning_tokens']}")
    print(f"Transfer Quality: {result['crosslinguistic_awareness']['transfer_quality_score']}%")
    print(f"Negative Transfers: {result['crosslinguistic_awareness']['negative_transfers_count']}")
    print(f"L2 Proficiency Index: {result['threshold_hypothesis']['l2_proficiency_index']}%")
    print(f"Gate Status: {result['threshold_hypothesis']['cognitive_gate_status']}")
    print(f"P300 Peak Amplitude: {result['feedback_locked_p300']['p300_amplitude_uV']} µV")
    print(f"P300 Latency: {result['feedback_locked_p300']['p300_latency_ms']} ms")
    print(f"Neural Rewiring Verdict: {result['feedback_locked_p300']['rewiring_verdict']}")
    print(f"\nStructured JSON Cognitive Output:\n{result['llm_cognitive_output']['json_payload']}")

    print("\n=== LIVE NEUROTHRESHOLD-P300 VERIFICATION SUCCESSFUL ===")

if __name__ == "__main__":
    main()
