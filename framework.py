"""Reference technical framework for Industrial Traffic Insight.

This module captures a lightweight, testable representation of the
V4×V2 merged architecture: a dual-path pipeline with preprocessing,
semantic reduction, and an assetization feedback loop.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import List


@dataclass(frozen=True)
class Stage:
    name: str
    purpose: str
    inputs: List[str]
    outputs: List[str]
    guardrails: List[str] = field(default_factory=list)
    techniques: List[str] = field(default_factory=list)


@dataclass(frozen=True)
class Pathway:
    name: str
    objective: str
    stages: List[Stage]
    outputs: List[str]


@dataclass(frozen=True)
class DataModel:
    flows: List[str]
    fields: List[str]
    point_candidates: List[str]
    assets: List[str]


@dataclass(frozen=True)
class Framework:
    name: str
    goals: List[str]
    constraints: List[str]
    pathways: List[Pathway]
    data_model: DataModel
    assetization: List[str]
    validation: List[str]


def build_framework() -> Framework:
    """Build the reference framework definition."""

    guardrails = [
        "No TCP session establishment",
        "No protocol handshake",
        "No packet injection",
    ]

    acquisition = Stage(
        name="Traffic Acquisition",
        purpose="Capture complete industrial traffic passively.",
        inputs=["Mirror port", "Network TAP"],
        outputs=["PCAP/PCAPNG", "L2/L3/L4 metadata"],
        guardrails=guardrails,
        techniques=[
            "SPAN/TAP monitoring",
            "Ring buffer capture",
            "Time sync with NTP/PTP",
        ],
    )

    preprocessing = Stage(
        name="Preprocessing & Indexing",
        purpose="Group flows, bucket time, and reduce low-signal noise.",
        inputs=["PCAP/PCAPNG"],
        outputs=["flow_id index", "time buckets", "filtered frames"],
        guardrails=[
            "Keep raw packets available for replay",
            "Do not drop protocol-carrying payloads",
        ],
        techniques=[
            "Five-tuple/TCP stream grouping",
            "1s/5s time slicing",
            "Keepalive/broadcast filtering",
        ],
    )

    structuring = Stage(
        name="Dissection & Structuring",
        purpose="Transform packets into structured fields and flows.",
        inputs=["Filtered frames"],
        outputs=[
            "Protocol fields",
            "TCP stream context",
            "Request/response direction",
        ],
        guardrails=[
            "Leverage Wireshark/TShark dissectors",
            "Preserve raw payloads when fields are unknown",
        ],
        techniques=[
            "TShark JSON/fields export",
            "Stream reassembly",
            "Field-path indexing",
        ],
    )

    fast_semantics = Stage(
        name="Fast Semantic Reduction",
        purpose="Produce onsite candidate points with bounded latency.",
        inputs=["Structured protocol fields"],
        outputs=[
            "Top flows",
            "Top-N point candidates",
            "Initial confidence scores",
        ],
        guardrails=[
            "Focus on read/write pairs",
            "Prioritize high-variance fields",
            "Bound processing latency",
        ],
        techniques=[
            "Request/response pairing",
            "Field variance scoring",
            "Flow prioritization",
        ],
    )

    deep_semantics = Stage(
        name="Deep Semantic Analysis",
        purpose="Improve coverage, accuracy, and reuse across captures.",
        inputs=["Structured protocol fields", "Candidate points"],
        outputs=["High-confidence point library", "Protocol variants"],
        guardrails=[
            "Maintain protocol-variant tolerance",
            "Keep confidence model explainable",
        ],
        techniques=[
            "Cross-session aggregation",
            "Anomaly and stability scoring",
            "Behavior pattern inference",
        ],
    )

    fast_path = Pathway(
        name="Fast Path",
        objective="Minute-level onsite discovery of critical flows and points.",
        stages=[acquisition, preprocessing, structuring, fast_semantics],
        outputs=[
            "Top flows",
            "Top-N point candidates",
            "Realtime value stream",
        ],
    )

    deep_path = Pathway(
        name="Deep Path",
        objective="Offline refinement and assetization for reuse.",
        stages=[structuring, deep_semantics],
        outputs=[
            "High-confidence point assets",
            "Protocol/firmware variance mapping",
        ],
    )

    data_model = DataModel(
        flows=["flow_id", "five-tuple", "protocol", "direction", "time window"],
        fields=["field path", "value", "timeseries", "change rate"],
        point_candidates=[
            "address",
            "length",
            "datatype",
            "direction",
            "cycle",
            "confidence",
            "source flow",
        ],
        assets=[
            "point fingerprint",
            "version context",
            "validation record",
            "reuse scope",
        ],
    )

    return Framework(
        name="Industrial Traffic Insight",
        goals=[
            "Extract usable device data from legacy PLCs without modification.",
            "Provide reusable, dynamic point tables and realtime data feeds.",
            "Enable rapid onsite identification of critical traffic flows.",
        ],
        constraints=[
            "No PLC program changes",
            "No active connections or commands",
            "No additional communication load",
            "Operate within onsite time windows",
        ],
        pathways=[fast_path, deep_path],
        data_model=data_model,
        assetization=[
            "Point fingerprinting",
            "Versioned asset catalog",
            "Feedback-driven confidence updates",
        ],
        validation=[
            "Correlate with HMI polling schedules",
            "Spot-check with controlled state changes",
            "Log confidence and re-validate in follow-up captures",
        ],
    )
