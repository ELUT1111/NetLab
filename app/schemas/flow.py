"""Pydantic model for data flow simulation steps."""

from pydantic import BaseModel


class FlowStep(BaseModel):
    """A single step in the data flow simulation."""
    id: int
    side: str
    layer: int
    layer_name: str
    action: str
    pdu_before: str
    pdu_after: str
    header_added: str
    description: str
    detail: str
    visual: str
