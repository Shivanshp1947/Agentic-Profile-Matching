from typing import TypedDict, List, Dict


class AgentState(TypedDict):
    messages: List[str]
    job_description: str
    requirements: Dict
    candidates: List[Dict]
    rankings: List[Dict]
    feedback: str
    final_report: str