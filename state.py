from typing import TypedDict, List, Dict, Any


class AgentState(TypedDict):

    symptoms: str

    confidence: float

    diagnosis: list

    clarification_question: str

    recommendations: list

    red_flags: list

    medical_context: str

    report: dict