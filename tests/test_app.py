from fastapi.testclient import TestClient

from app.factory import create_app
from app.services.subnet_service import calculate_ipv4_subnet


def test_core_pages_render():
    with TestClient(create_app()) as client:
        for path in [
            "/",
            "/roadmap",
            "/subnetting",
            "/osi",
            "/tcpip",
            "/flow",
            "/tcp-congestion",
            "/packet-lab",
            "/pcap-library",
            "/troubleshooting",
            "/practice-cases",
            "/network-design",
            "/topology",
            "/routing-visualizer",
            "/ipv6",
            "/security-labs",
            "/protocol-map",
            "/learning-graph",
            "/content-map",
            "/tools",
            "/field-parser",
            "/compare",
            "/cheatsheets",
            "/search",
            "/quiz",
            "/exam-mode",
            "/health",
        ]:
            response = client.get(path)
            assert response.status_code == 200
            assert "text/html" in response.headers["content-type"]


def test_api_returns_learning_data():
    with TestClient(create_app()) as client:
        osi_response = client.get("/api/osi-layers")
        quiz_response = client.get("/api/quiz")
        search_response = client.get("/api/search", params={"q": "BDP"})
        filtered_search_response = client.get("/api/search", params={"q": "TCP", "content_type": "special"})
        graph_response = client.get("/api/learning-graph")
        health_response = client.get("/api/content-health")
        advanced_response = client.get("/api/advanced-learning")

    assert osi_response.status_code == 200
    assert len(osi_response.json()) == 7
    assert quiz_response.status_code == 200
    assert len(quiz_response.json()) >= 100
    first_question = quiz_response.json()[0]
    assert first_question["difficulty"]
    assert first_question["qtype"]
    assert isinstance(first_question["skills"], list)
    assert search_response.status_code == 200
    assert len(search_response.json()["results"]) >= 1
    assert filtered_search_response.status_code == 200
    assert any(item["type"] == "专项" for item in filtered_search_response.json()["results"])
    assert graph_response.status_code == 200
    assert len(graph_response.json()["nodes"]) >= 10
    assert health_response.status_code == 200
    health = health_response.json()
    assert health["protocol_details"] >= 40
    assert health["quiz_questions"] >= 100
    assert health["status"] in {"ok", "needs_attention"}
    assert advanced_response.status_code == 200
    advanced = advanced_response.json()
    assert len(advanced["practice_cases"]) >= 3
    assert len(advanced["security_labs"]) >= 3
    assert len(advanced["interview_prompts"]) >= 4
    assert len(advanced["tcp_congestion"]) >= 2
    assert len(advanced["pcap_samples"]) >= 4
    assert "tcp" in advanced["field_parsers"]
    assert len(advanced["network_design_cases"]) >= 3


def test_protocol_slug_alias_resolves():
    with TestClient(create_app()) as client:
        response = client.get("/protocol/http")

    assert response.status_code == 200
    assert "HTTP" in response.text


def test_protocol_page_includes_sources():
    with TestClient(create_app()) as client:
        response = client.get("/protocol/tcp")

    assert response.status_code == 200
    assert "RFC 9293" in response.text


def test_ieee_802_protocol_pages_resolve():
    with TestClient(create_app()) as client:
        for path in [
            "/protocol/ieee-802-x",
            "/protocol/802.1q",
            "/protocol/802.3",
            "/protocol/802.11",
            "/protocol/802.1x",
            "/protocol/802.1p",
            "/protocol/802.1w",
            "/protocol/802.1s",
            "/protocol/ieee-802-15",
        ]:
            response = client.get(path)
            assert response.status_code == 200


def test_10base_protocol_pages_resolve():
    with TestClient(create_app()) as client:
        for path in [
            "/protocol/10base",
            "/protocol/10base-t",
            "/protocol/10base2",
            "/protocol/10base5",
            "/protocol/10base-fl",
            "/protocol/ethernet-phy",
        ]:
            response = client.get(path)
            assert response.status_code == 200


def test_error_checking_protocol_page_resolves():
    with TestClient(create_app()) as client:
        response = client.get("/protocol/checksum-hamming-crc")

    assert response.status_code == 200
    assert "差错校验" in response.text
    assert "海明码" in response.text


def test_traffic_shaping_protocol_page_resolves():
    with TestClient(create_app()) as client:
        response = client.get("/protocol/traffic-shaping-congestion-control")

    assert response.status_code == 200
    assert "流量整形" in response.text
    assert "拥塞控制" in response.text


def test_routing_algorithms_protocol_page_resolves():
    with TestClient(create_app()) as client:
        response = client.get("/protocol/routing-algorithms")

    assert response.status_code == 200
    assert "路由算法" in response.text
    assert "Dijkstra" in response.text


def test_gap_fill_protocol_pages_resolve():
    with TestClient(create_app()) as client:
        for path in [
            "/protocol/wi-fi-advanced",
            "/protocol/network-security",
            "/protocol/modern-web-networking",
            "/protocol/performance-troubleshooting",
            "/protocol/network-tools",
        ]:
            response = client.get(path)
            assert response.status_code == 200


def test_subnet_calculation_service():
    result = calculate_ipv4_subnet("192.168.10.37/27")

    assert result["subnet_mask"] == "255.255.255.224"
    assert result["network_address"] == "192.168.10.32"
    assert result["broadcast_address"] == "192.168.10.63"
    assert result["usable_range"] == "192.168.10.33 - 192.168.10.62"
    assert result["usable_hosts"] == 30


def test_subnet_calculation_api_validation():
    with TestClient(create_app()) as client:
        ok_response = client.get("/api/subnet/calculate", params={"cidr": "10.20.7.129/25"})
        bad_response = client.get("/api/subnet/calculate", params={"cidr": "10.20.7.999/25"})
        route_practice = client.get("/api/route/practice")

    assert ok_response.status_code == 200
    assert ok_response.json()["network_address"] == "10.20.7.128"
    assert bad_response.status_code == 400
    assert route_practice.status_code == 200
    assert route_practice.json()["answer"]["prefix"]


def test_quiz_questions_are_well_formed():
    with TestClient(create_app()) as client:
        questions = client.get("/api/quiz").json()

    for question in questions:
        assert question["q"]
        assert len(question["options"]) >= 2
        assert 0 <= question["answer"] < len(question["options"])
        assert question["category"]
        assert question["explain"]


def test_advanced_lab_apis_return_data():
    with TestClient(create_app()) as client:
        packet_response = client.get("/api/packet-scenarios")
        troubleshooting_response = client.get("/api/troubleshooting-scenarios")
        topology_response = client.get("/api/topology")
        graph_response = client.get("/api/protocol-graph")

    assert packet_response.status_code == 200
    assert len(packet_response.json()) >= 9
    assert troubleshooting_response.status_code == 200
    assert len(troubleshooting_response.json()) >= 14
    assert topology_response.status_code == 200
    assert len(topology_response.json()["nodes"]) >= 10
    assert len(topology_response.json()["scenarios"]) >= 5
    assert graph_response.status_code == 200
    assert len(graph_response.json()["edges"]) >= 8


def test_topology_path_simulation():
    with TestClient(create_app()) as client:
        routed = client.get("/api/topology/path", params={"source": "pc-a", "target": "web"})
        switched = client.get("/api/topology/path", params={"source": "pc-a", "target": "pc-b"})

    assert routed.status_code == 200
    assert routed.json()["same_subnet"] is False
    assert routed.json()["path"] == ["pc-a", "switch-a", "router-a", "web"]
    assert switched.status_code == 200
    assert switched.json()["same_subnet"] is True
