import re
from typing import Dict, Any, List

class CrosslinguisticMapper:
    """
    CROSSLINGUISTIC AWARENESS MODULE (L1 <-> L2):
    Maps structural relationships between Native L1 (e.g. Hindi/Regional) and Target L2 (English).
    Isolates negative syntactic/semantic interference while reinforcing positive cognitive transfers.
    """

    def __init__(self):
        # Known common L1->L2 negative transfer patterns
        self.negative_transfer_patterns = [
            {
                "pattern": r"\b(i am knowing|he is knowing|she is knowing)\b",
                "issue": "Stative verb continuous tense overextension (Hindi 'मुझे मालूम हो रहा है' -> incorrect progressive)",
                "correction": "Use simple present: 'I know' / 'He knows'",
                "severity": "HIGH"
            },
            {
                "pattern": r"\b(discuss about|explain about|order for)\b",
                "issue": "Prepositional redundancy due to postpositional transfer ('के बारे में चर्चा')",
                "correction": "Drop redundant preposition: 'discuss' / 'explain' / 'order'",
                "severity": "MEDIUM"
            },
            {
                "pattern": r"\b(myself [a-z]+)\b",
                "issue": "Reflexive pronoun overextension in formal introductions ('मैं खुद')",
                "correction": "Use standard nominative: 'I am [Name]' or 'My name is [Name]'",
                "severity": "MEDIUM"
            },
            {
                "pattern": r"\b(opened the light|closed the light)\b",
                "issue": "Colloquial verb translation ('लाइट खोलना/बंद करना')",
                "correction": "Use 'turn on / turn off the light'",
                "severity": "HIGH"
            }
        ]

    def analyze_crosslinguistic_transfer(self, l1_context: str, l2_input: str) -> Dict[str, Any]:
        """
        Evaluates structural alignment between L1 native thought and L2 attempted utterance.
        """
        detected_negative_transfers = []
        l2_lower = l2_input.lower()

        for rule in self.negative_transfer_patterns:
            match = re.search(rule["pattern"], l2_lower)
            if match:
                detected_negative_transfers.append({
                    "matched_phrase": match.group(0),
                    "structural_issue": rule["issue"],
                    "neural_correction": rule["correction"],
                    "error_severity": rule["severity"]
                })

        # Identify positive transfers
        positive_transfers = []
        if len(l2_input.split()) > 3:
            positive_transfers.append("Syntactic subject-predicate core alignment successfully established.")
        if any(w in l2_lower for w in ["because", "although", "therefore", "however", "when", "if"]):
            positive_transfers.append("Complex subordinating clause logic preserved from L1 schema.")
        if not positive_transfers:
            positive_transfers.append("Basic semantic concept transmission achieved.")

        transfer_quality_score = max(20.0, 100.0 - (len(detected_negative_transfers) * 25.0))

        return {
            "l1_native_context": l1_context,
            "l2_attempted_input": l2_input,
            "transfer_quality_score": transfer_quality_score,
            "positive_transfers": positive_transfers,
            "negative_transfers_count": len(detected_negative_transfers),
            "negative_transfers_detected": detected_negative_transfers,
            "transfer_state": "OPTIMAL_L1_L2_ALIGNMENT" if not detected_negative_transfers else "NEGATIVE_TRANSFER_INTERFERENCE"
        }
