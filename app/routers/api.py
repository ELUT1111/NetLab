"""JSON API routes."""

from fastapi import APIRouter, Depends, Query

from app.dependencies import get_data_service
from app.services.data_service import DataService
from app.services.lab_service import (
    get_packet_scenarios,
    get_protocol_graph,
    get_topology,
    get_troubleshooting_scenarios,
    simulate_topology_path,
)
from app.services.subnet_service import calculate_ipv4_subnet, generate_route_practice, generate_subnet_practice

router = APIRouter(prefix="/api", tags=["api"])


@router.get("/osi-layers")
async def get_osi_layers(data_svc: DataService = Depends(get_data_service)):
    return data_svc.get_osi_layers_dicts()


@router.get("/tcpip-layers")
async def get_tcpip_layers(data_svc: DataService = Depends(get_data_service)):
    return data_svc.get_tcpip_layers_dicts()


@router.get("/flow-steps")
async def get_flow_steps(data_svc: DataService = Depends(get_data_service)):
    return data_svc.get_flow_steps_dicts()


@router.get("/flow-steps/real")
async def get_real_flow_steps(data_svc: DataService = Depends(get_data_service)):
    return data_svc.get_real_tcpip_flow_steps_dicts()


@router.get("/quiz")
async def get_quiz(data_svc: DataService = Depends(get_data_service)):
    return data_svc.get_quiz_questions_dicts()


@router.get("/search")
async def search_learning_content(
    q: str = Query("", max_length=100),
    content_type: str = Query("all", max_length=20),
    difficulty: str = Query("all", max_length=20),
    data_svc: DataService = Depends(get_data_service),
):
    return data_svc.search_filtered(q, content_type, difficulty)


@router.get("/learning-graph")
async def get_learning_dependency_graph(data_svc: DataService = Depends(get_data_service)):
    return data_svc.get_learning_graph()


@router.get("/content-health")
async def get_content_health(data_svc: DataService = Depends(get_data_service)):
    return data_svc.get_content_health()


@router.get("/advanced-learning")
async def get_advanced_learning(data_svc: DataService = Depends(get_data_service)):
    return data_svc.get_advanced_learning()


@router.get("/subnet/calculate")
async def calculate_subnet(cidr: str = Query(..., min_length=4, max_length=32)):
    return calculate_ipv4_subnet(cidr)


@router.get("/subnet/practice")
async def get_subnet_practice():
    return generate_subnet_practice()


@router.get("/route/practice")
async def get_route_practice():
    return generate_route_practice()


@router.get("/packet-scenarios")
async def get_packet_lab_scenarios():
    return get_packet_scenarios()


@router.get("/troubleshooting-scenarios")
async def get_troubleshooting_lab_scenarios():
    return get_troubleshooting_scenarios()


@router.get("/topology")
async def get_topology_lab():
    return get_topology()


@router.get("/topology/path")
async def get_topology_path(source: str = Query(...), target: str = Query(...)):
    return simulate_topology_path(source, target)


@router.get("/protocol-graph")
async def get_protocol_relationship_graph():
    return get_protocol_graph()
