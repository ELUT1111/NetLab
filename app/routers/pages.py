"""HTML page routes."""

import json

from fastapi import APIRouter, Depends, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from app.data.roadmap import CHECKPOINTS, ROADMAP_STAGES
from app.data.subnetting import ROUTE_EXAMPLE, SUBNETTING_EXAMPLES, SUBNETTING_SECTIONS
from app.dependencies import get_data_service, get_templates
from app.services.data_service import DataService
from app.services.lab_service import (
    get_packet_scenarios,
    get_protocol_graph,
    get_topology,
    get_troubleshooting_scenarios,
)

router = APIRouter(tags=["pages"])


@router.get("/", response_class=HTMLResponse)
async def index(
    request: Request,
    templates: Jinja2Templates = Depends(get_templates),
    data_svc: DataService = Depends(get_data_service),
):
    return templates.TemplateResponse(request, "index.html", {
        "request": request,
        "osi_layers": data_svc.get_osi_layers_dicts(),
        "tcpip_layers": data_svc.get_tcpip_layers_dicts(),
    })


@router.get("/osi", response_class=HTMLResponse)
async def osi_page(
    request: Request,
    templates: Jinja2Templates = Depends(get_templates),
    data_svc: DataService = Depends(get_data_service),
):
    return templates.TemplateResponse(request, "osi.html", {
        "request": request,
        "layers": data_svc.get_osi_layers_dicts(),
    })


@router.get("/tcpip", response_class=HTMLResponse)
async def tcpip_page(
    request: Request,
    templates: Jinja2Templates = Depends(get_templates),
    data_svc: DataService = Depends(get_data_service),
):
    return templates.TemplateResponse(request, "tcpip.html", {
        "request": request,
        "layers": data_svc.get_tcpip_layers_dicts(),
    })


@router.get("/roadmap", response_class=HTMLResponse)
async def roadmap_page(
    request: Request,
    templates: Jinja2Templates = Depends(get_templates),
):
    return templates.TemplateResponse(request, "roadmap.html", {
        "request": request,
        "stages": ROADMAP_STAGES,
        "checkpoints": CHECKPOINTS,
    })


@router.get("/subnetting", response_class=HTMLResponse)
async def subnetting_page(
    request: Request,
    templates: Jinja2Templates = Depends(get_templates),
):
    return templates.TemplateResponse(request, "subnetting.html", {
        "request": request,
        "sections": SUBNETTING_SECTIONS,
        "examples": SUBNETTING_EXAMPLES,
        "routes": ROUTE_EXAMPLE,
    })


@router.get("/flow", response_class=HTMLResponse)
async def flow_page(
    request: Request,
    templates: Jinja2Templates = Depends(get_templates),
    data_svc: DataService = Depends(get_data_service),
):
    return templates.TemplateResponse(request, "flow.html", {
        "request": request,
        "steps": json.dumps(data_svc.get_flow_steps_dicts(), ensure_ascii=False),
        "real_steps": json.dumps(data_svc.get_real_tcpip_flow_steps_dicts(), ensure_ascii=False),
    })


@router.get("/packet-lab", response_class=HTMLResponse)
async def packet_lab_page(
    request: Request,
    templates: Jinja2Templates = Depends(get_templates),
):
    return templates.TemplateResponse(request, "packet_lab.html", {
        "request": request,
        "scenarios": get_packet_scenarios(),
    })


@router.get("/troubleshooting", response_class=HTMLResponse)
async def troubleshooting_page(
    request: Request,
    templates: Jinja2Templates = Depends(get_templates),
):
    return templates.TemplateResponse(request, "troubleshooting.html", {
        "request": request,
        "scenarios": get_troubleshooting_scenarios(),
    })


@router.get("/topology", response_class=HTMLResponse)
async def topology_page(
    request: Request,
    templates: Jinja2Templates = Depends(get_templates),
):
    return templates.TemplateResponse(request, "topology.html", {
        "request": request,
        "topology": get_topology(),
    })


@router.get("/protocol-map", response_class=HTMLResponse)
async def protocol_map_page(
    request: Request,
    templates: Jinja2Templates = Depends(get_templates),
):
    return templates.TemplateResponse(request, "protocol_map.html", {
        "request": request,
        "graph": get_protocol_graph(),
    })


@router.get("/learning-graph", response_class=HTMLResponse)
async def learning_graph_page(
    request: Request,
    templates: Jinja2Templates = Depends(get_templates),
    data_svc: DataService = Depends(get_data_service),
):
    return templates.TemplateResponse(request, "learning_graph.html", {
        "request": request,
        "graph": data_svc.get_learning_graph(),
    })


@router.get("/search", response_class=HTMLResponse)
async def search_page(
    request: Request,
    q: str = "",
    content_type: str = "all",
    difficulty: str = "all",
    templates: Jinja2Templates = Depends(get_templates),
    data_svc: DataService = Depends(get_data_service),
):
    return templates.TemplateResponse(request, "search.html", {
        "request": request,
        "query": q,
        "content_type": content_type,
        "difficulty": difficulty,
        "results": data_svc.search_filtered(q, content_type, difficulty)["results"] if q else [],
    })


@router.get("/quiz", response_class=HTMLResponse)
async def quiz_page(
    request: Request,
    templates: Jinja2Templates = Depends(get_templates),
    data_svc: DataService = Depends(get_data_service),
):
    questions = data_svc.get_quiz_questions_dicts()
    return templates.TemplateResponse(request, "quiz.html", {
        "request": request,
        "questions": json.dumps(questions, ensure_ascii=False),
        "question_count": len(questions),
    })


@router.get("/tools", response_class=HTMLResponse)
async def tools_page(
    request: Request,
    templates: Jinja2Templates = Depends(get_templates),
    data_svc: DataService = Depends(get_data_service),
):
    reference = data_svc.get_reference_pages()
    return templates.TemplateResponse(request, "tools.html", {
        "request": request,
        "tools": reference["tools"],
    })


@router.get("/content-map", response_class=HTMLResponse)
async def content_map_page(
    request: Request,
    templates: Jinja2Templates = Depends(get_templates),
    data_svc: DataService = Depends(get_data_service),
):
    reference = data_svc.get_reference_pages()
    return templates.TemplateResponse(request, "content_map.html", {
        "request": request,
        "content_map": reference["content_map"],
    })


@router.get("/compare", response_class=HTMLResponse)
async def compare_page(
    request: Request,
    templates: Jinja2Templates = Depends(get_templates),
    data_svc: DataService = Depends(get_data_service),
):
    reference = data_svc.get_reference_pages()
    return templates.TemplateResponse(request, "compare.html", {
        "request": request,
        "comparisons": reference["comparisons"],
    })


@router.get("/cheatsheets", response_class=HTMLResponse)
async def cheatsheets_page(
    request: Request,
    templates: Jinja2Templates = Depends(get_templates),
    data_svc: DataService = Depends(get_data_service),
):
    reference = data_svc.get_reference_pages()
    return templates.TemplateResponse(request, "cheatsheets.html", {
        "request": request,
        "cheatsheets": reference["cheatsheets"],
    })


@router.get("/health", response_class=HTMLResponse)
async def health_page(
    request: Request,
    templates: Jinja2Templates = Depends(get_templates),
    data_svc: DataService = Depends(get_data_service),
):
    return templates.TemplateResponse(request, "health.html", {
        "request": request,
        "health": data_svc.get_content_health(),
    })


@router.get("/practice-cases", response_class=HTMLResponse)
async def practice_cases_page(
    request: Request,
    templates: Jinja2Templates = Depends(get_templates),
    data_svc: DataService = Depends(get_data_service),
):
    advanced = data_svc.get_advanced_learning()
    return templates.TemplateResponse(request, "practice_cases.html", {
        "request": request,
        "cases": advanced["practice_cases"],
    })


@router.get("/routing-visualizer", response_class=HTMLResponse)
async def routing_visualizer_page(
    request: Request,
    templates: Jinja2Templates = Depends(get_templates),
    data_svc: DataService = Depends(get_data_service),
):
    advanced = data_svc.get_advanced_learning()
    return templates.TemplateResponse(request, "routing_visualizer.html", {
        "request": request,
        "visualizer": json.dumps(advanced["routing_visualizer"], ensure_ascii=False),
        "concepts": advanced["routing_visualizer"]["concepts"],
    })


@router.get("/ipv6", response_class=HTMLResponse)
async def ipv6_page(
    request: Request,
    templates: Jinja2Templates = Depends(get_templates),
    data_svc: DataService = Depends(get_data_service),
):
    advanced = data_svc.get_advanced_learning()
    return templates.TemplateResponse(request, "ipv6.html", {
        "request": request,
        "module": advanced["ipv6_module"],
    })


@router.get("/security-labs", response_class=HTMLResponse)
async def security_labs_page(
    request: Request,
    templates: Jinja2Templates = Depends(get_templates),
    data_svc: DataService = Depends(get_data_service),
):
    advanced = data_svc.get_advanced_learning()
    return templates.TemplateResponse(request, "security_labs.html", {
        "request": request,
        "labs": advanced["security_labs"],
    })


@router.get("/exam-mode", response_class=HTMLResponse)
async def exam_mode_page(
    request: Request,
    templates: Jinja2Templates = Depends(get_templates),
    data_svc: DataService = Depends(get_data_service),
):
    questions = data_svc.get_quiz_questions_dicts()
    advanced = data_svc.get_advanced_learning()
    return templates.TemplateResponse(request, "exam_mode.html", {
        "request": request,
        "questions": json.dumps(questions, ensure_ascii=False),
        "question_count": len(questions),
        "prompts": advanced["interview_prompts"],
    })


@router.get("/tcp-congestion", response_class=HTMLResponse)
async def tcp_congestion_page(
    request: Request,
    templates: Jinja2Templates = Depends(get_templates),
    data_svc: DataService = Depends(get_data_service),
):
    advanced = data_svc.get_advanced_learning()
    return templates.TemplateResponse(request, "tcp_congestion.html", {
        "request": request,
        "scenarios": json.dumps(advanced["tcp_congestion"], ensure_ascii=False),
    })


@router.get("/pcap-library", response_class=HTMLResponse)
async def pcap_library_page(
    request: Request,
    templates: Jinja2Templates = Depends(get_templates),
    data_svc: DataService = Depends(get_data_service),
):
    advanced = data_svc.get_advanced_learning()
    return templates.TemplateResponse(request, "pcap_library.html", {
        "request": request,
        "samples": advanced["pcap_samples"],
    })


@router.get("/field-parser", response_class=HTMLResponse)
async def field_parser_page(
    request: Request,
    templates: Jinja2Templates = Depends(get_templates),
    data_svc: DataService = Depends(get_data_service),
):
    advanced = data_svc.get_advanced_learning()
    return templates.TemplateResponse(request, "field_parser.html", {
        "request": request,
        "parsers": json.dumps(advanced["field_parsers"], ensure_ascii=False),
    })


@router.get("/network-design", response_class=HTMLResponse)
async def network_design_page(
    request: Request,
    templates: Jinja2Templates = Depends(get_templates),
    data_svc: DataService = Depends(get_data_service),
):
    advanced = data_svc.get_advanced_learning()
    return templates.TemplateResponse(request, "network_design.html", {
        "request": request,
        "cases": advanced["network_design_cases"],
    })


@router.get("/protocol/{name}", response_class=HTMLResponse)
async def protocol_page(
    name: str,
    request: Request,
    templates: Jinja2Templates = Depends(get_templates),
    data_svc: DataService = Depends(get_data_service),
):
    protocol = data_svc.get_protocol_detail(name)
    layer_info, back_url = data_svc.find_protocol_layer(name)
    return templates.TemplateResponse(request, "protocol.html", {
        "request": request,
        "protocol": protocol,
        "sources": data_svc.get_protocol_sources(protocol["name"]),
        "layer_info": layer_info,
        "back_url": back_url,
    })
