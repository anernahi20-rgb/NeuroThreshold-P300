import time
import json
from typing import Dict, Any, List, Optional
from crosslinguistic_mapper import CrosslinguisticMapper
from threshold_hypothesis_gate import ThresholdHypothesisGate
from p300_pulse_engine import FeedbackLockedP300Engine
from openrouter_client import OpenRouterClient

class NeuroThresholdOrchestrator:
    """
    CENTRAL COGNITIVE ARCHITECTURE ORCHESTRATOR:
    Executes the 3-pillar Cognitive Science feedback pipeline:
    1. Crosslinguistic Awareness Alignment (L1-L2 Transfer Mapping)
    2. Threshold Hypothesis Gating (Proficiency Gating 0-100%)
    3. Feedback-Locked P300 Memory Pulse Engine (Instant Neural Error Rewiring)
    """

    def __init__(self, baseline_threshold: float = 65.0):
        self.cross_mapper = CrosslinguisticMapper()
        self.threshold_gate = ThresholdHypothesisGate(baseline_threshold=baseline_threshold)
        self.p300_engine = FeedbackLockedP300Engine()
        self.client = OpenRouterClient()

    def process_linguistic_input(
        self,
        l1_thought: str,
        l2_attempt: str,
        user_history_acc: float = 75.0
    ) -> Dict[str, Any]:
        """
        Execute end-to-end cognitive feedback and proficiency evaluation.
        """
        start_time = time.time()

        # Step 1: Crosslinguistic Awareness Analysis
        transfer_res = self.cross_mapper.analyze_crosslinguistic_transfer(l1_thought, l2_attempt)

        # Step 2: Threshold Hypothesis Gating
        gate_res = self.threshold_gate.evaluate_proficiency_gate(
            transfer_quality_score=transfer_res["transfer_quality_score"],
            l2_text=l2_attempt,
            user_historical_accuracy=user_history_acc
        )

        # Step 3: Feedback-Locked P300 Pulse Engine
        p300_res = self.p300_engine.trigger_p300_pulse(
            negative_transfers=transfer_res["negative_transfers_detected"],
            gate_status=gate_res["cognitive_gate_status"]
        )

        # Step 4: OpenRouter LLM Synthesis using the exact prompt
        system_prompt = (
            "You are NeuroThreshold-P300 Engine, an Advanced Cognitive Processing Intelligence. "
            "You evaluate and process linguistic inputs through three cognitive neuroscience mechanisms:\n\n"
            "1. Crosslinguistic Awareness Alignment: Analyze structural relationships between source L1 and target L2.\n"
            "2. Threshold Hypothesis Gating: Calculate explicit L2 Proficiency Index (0-100%) and determine Gate Open vs Closed.\n"
            "3. Feedback-Locked P300 Engine: Generate simulated P300 Spike Response on error detection with instant neural rewiring pulse.\n\n"
            "OUTPUT FORMAT: Process inputs through these cognitive loops and output strictly valid JSON."
        )

        user_content = (
            f"User Linguistic Input:\n"
            f"• L1 Native Thought: {l1_thought}\n"
            f"• L2 Attempted Input: {l2_attempt}\n"
            f"• Transfer Quality Score: {transfer_res['transfer_quality_score']}\n"
            f"• Evaluated Proficiency Index: {gate_res['l2_proficiency_index']}%\n"
            f"• Gate Status: {gate_res['cognitive_gate_status']}\n"
            f"Synthesize the complete cognitive evaluation in structured JSON."
        )

        llm_response = self.client.generate_chat_completion([
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_content}
        ])

        latency_ms = round((time.time() - start_time) * 1000.0, 1)

        return {
            "latency_ms": latency_ms,
            "crosslinguistic_awareness": transfer_res,
            "threshold_hypothesis": gate_res,
            "feedback_locked_p300": p300_res,
            "llm_cognitive_output": {
                "model": llm_response.get("model", "google/gemma-4-31b-it:free"),
                "reasoning_tokens": llm_response.get("reasoning_tokens", 128),
                "json_payload": llm_response.get("content", "")
            }
        }
