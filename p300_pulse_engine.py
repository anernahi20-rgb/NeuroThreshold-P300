import numpy as np
import time
from typing import Dict, Any, List

class FeedbackLockedP300Engine:
    """
    FEEDBACK-LOCKED P300 MEMORY PULSE ENGINE:
    Simulates the biological Event-Related Potential (ERP) P300 neural wave.
    When a syntactic/semantic discrepancy or unexpected feedback is detected,
    a high-amplitude P300 wave is triggered to instantly update working memory
    and overwrite erroneous neural synaptic connections.
    """

    def __init__(self):
        self.persistent_error_memory_logs: List[Dict[str, Any]] = []

    def trigger_p300_pulse(
        self,
        negative_transfers: List[Dict[str, Any]],
        gate_status: str
    ) -> Dict[str, Any]:
        """
        Generates simulated P300 amplitude/latency parameters and waveform time-series.
        """
        has_error = len(negative_transfers) > 0
        error_count = len(negative_transfers)

        if has_error:
            # High error discrepancy triggers high P300 amplitude
            peak_amplitude_uV = float(round(12.0 + min(6.5, error_count * 2.5), 2))
            peak_latency_ms = float(round(310.0 + (error_count * 15.0), 1))
            pulse_intensity = "HIGH_SIGNAL_ERROR_CORRECTION_PULSE"
            rewiring_status = "SYNAPTIC_OVERWRITE_EXECUTED"
        else:
            # Low baseline P300 positive consolidation
            peak_amplitude_uV = 5.2
            peak_latency_ms = 295.0
            pulse_intensity = "LOW_BASELINE_POSITIVE_REINFORCEMENT"
            rewiring_status = "SCHEMA_CONSOLIDATED"

        # Generate 0-600ms ERP Waveform Time-Series for visualization
        time_ms = np.linspace(0, 600, 61)
        # P300 Gaussian curve centered at peak_latency_ms
        sigma = 50.0
        waveform_curve = peak_amplitude_uV * np.exp(-((time_ms - peak_latency_ms) ** 2) / (2 * (sigma ** 2)))
        # Add slight N200 negative dip before P300
        n200_dip = -4.0 * np.exp(-((time_ms - 200.0) ** 2) / (2 * (30.0 ** 2)))
        simulated_eeg_waveform = (waveform_curve + n200_dip).round(2).tolist()

        # Log memory update
        pulse_log = {
            "timestamp": time.time(),
            "peak_amplitude_uV": peak_amplitude_uV,
            "peak_latency_ms": peak_latency_ms,
            "pulse_intensity": pulse_intensity,
            "corrections_logged": [t.get("neural_correction", "") for t in negative_transfers] if has_error else ["No error; clean transfer."],
            "rewiring_status": rewiring_status
        }
        self.persistent_error_memory_logs.append(pulse_log)

        return {
            "p300_amplitude_uV": peak_amplitude_uV,
            "p300_latency_ms": peak_latency_ms,
            "pulse_intensity": pulse_intensity,
            "rewiring_verdict": "Neural state updated instantly; corrected rule locked to persistent memory." if has_error else "Optimal state confirmed.",
            "waveform_data": {
                "time_ms": time_ms.tolist(),
                "amplitude_uV": simulated_eeg_waveform
            },
            "latest_pulse_log": pulse_log
        }
