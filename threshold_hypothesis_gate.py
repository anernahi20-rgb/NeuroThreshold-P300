from typing import Dict, Any, List

class ThresholdHypothesisGate:
    """
    THRESHOLD HYPOTHESIS PROFICIENCY GATE (Cummins, 1979):
    Evaluates whether learner has crossed the linguistic threshold necessary to access
    advanced cognitive advantages without cognitive overload.
    - Gate Open (> Threshold): Unlocks complex abstract reasoning and creative synthesis.
    - Gate Closed (< Threshold): Restricts to foundational scaffolding & error repair.
    """

    def __init__(self, baseline_threshold: float = 65.0):
        self.baseline_threshold = baseline_threshold

    def evaluate_proficiency_gate(
        self,
        transfer_quality_score: float,
        l2_text: str,
        user_historical_accuracy: float = 75.0
    ) -> Dict[str, Any]:
        """
        Calculates L2 proficiency index and gates cognitive task pathways.
        """
        word_count = len(l2_text.split())
        vocab_richness = len(set(l2_text.lower().split())) / max(1, word_count)

        # Composite proficiency score
        length_factor = min(20.0, word_count * 2.0)
        vocab_factor = min(20.0, vocab_richness * 20.0)
        transfer_factor = (transfer_quality_score / 100.0) * 40.0
        history_factor = (user_historical_accuracy / 100.0) * 20.0

        proficiency_index = float(round(min(100.0, length_factor + vocab_factor + transfer_factor + history_factor), 1))

        gate_open = proficiency_index >= self.baseline_threshold

        if gate_open:
            gate_status = "GATE_OPEN_ADVANCED_UNLOCKED"
            unlocked_mode = "Advanced Abstract Discourse & Metacognitive Reasoning"
            guidance = "User exceeds threshold; proceed with nuanced, high-complexity cognitive challenges."
        else:
            gate_status = "GATE_CLOSED_FOUNDATIONAL_ENFORCED"
            unlocked_mode = "Foundational Scaffolding & Syntactic Repair"
            guidance = "Proficiency below threshold; enforce foundational grammar reinforcement to prevent cognitive deficits."

        return {
            "l2_proficiency_index": proficiency_index,
            "baseline_threshold": self.baseline_threshold,
            "cognitive_gate_status": gate_status,
            "gate_open": gate_open,
            "unlocked_learning_mode": unlocked_mode,
            "pedagogical_guidance": guidance
        }
