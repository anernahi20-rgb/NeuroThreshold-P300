import unittest
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

from crosslinguistic_mapper import CrosslinguisticMapper
from threshold_hypothesis_gate import ThresholdHypothesisGate
from p300_pulse_engine import FeedbackLockedP300Engine
from neurothreshold_orchestrator import NeuroThresholdOrchestrator

class TestNeuroThresholdP300(unittest.TestCase):

    def setUp(self):
        self.mapper = CrosslinguisticMapper()
        self.gate = ThresholdHypothesisGate(baseline_threshold=65.0)
        self.p300 = FeedbackLockedP300Engine()

    def test_crosslinguistic_negative_transfer_detection(self):
        res = self.mapper.analyze_crosslinguistic_transfer(
            "मुझे मालूम है",
            "I am knowing the answer."
        )
        self.assertEqual(res["negative_transfers_count"], 1)
        self.assertEqual(res["transfer_state"], "NEGATIVE_TRANSFER_INTERFERENCE")

    def test_threshold_hypothesis_gate_open_and_closed(self):
        # Closed gate test (short text, low transfer quality)
        res_closed = self.gate.evaluate_proficiency_gate(transfer_quality_score=30.0, l2_text="I go", user_historical_accuracy=40.0)
        self.assertFalse(res_closed["gate_open"])
        self.assertEqual(res_closed["cognitive_gate_status"], "GATE_CLOSED_FOUNDATIONAL_ENFORCED")

        # Open gate test (rich vocabulary, high transfer quality)
        res_open = self.gate.evaluate_proficiency_gate(
            transfer_quality_score=95.0,
            l2_text="Cognitive neuroscience empowers multi-agent architectures with unprecedented resilience.",
            user_historical_accuracy=90.0
        )
        self.assertTrue(res_open["gate_open"])
        self.assertEqual(res_open["cognitive_gate_status"], "GATE_OPEN_ADVANCED_UNLOCKED")

    def test_p300_pulse_waveform_generation(self):
        errors = [{"neural_correction": "Use simple present"}]
        res = self.p300.trigger_p300_pulse(errors, "GATE_CLOSED_FOUNDATIONAL_ENFORCED")
        self.assertGreater(res["p300_amplitude_uV"], 10.0)
        self.assertEqual(len(res["waveform_data"]["amplitude_uV"]), 61)

if __name__ == "__main__":
    unittest.main()
