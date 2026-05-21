"""Pydantic models for OSI and TCP/IP layer data."""

from pydantic import BaseModel


class Protocol(BaseModel):
    """A network protocol within a layer."""
    name: str
    port: str
    desc: str
    headers: list[str] | None = None


class Layer(BaseModel):
    """Base model for a network layer."""
    number: int
    name: str
    name_en: str
    pdu: str
    icon: str
    color: str
    function: str
    key_concepts: list[str]
    protocols: list[Protocol]


class OsiLayer(Layer):
    """OSI model layer."""
    pass


class TcpipLayer(Layer):
    """TCP/IP model layer — adds OSI mapping."""
    osi_mapping: str
