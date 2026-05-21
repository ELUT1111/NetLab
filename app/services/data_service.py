"""Data service: validates raw data through Pydantic, caches results."""

import logging
import re
from typing import Any

from app.data.advanced_learning import (
    FIELD_PARSERS,
    INTERVIEW_PROMPTS,
    IPV6_MODULE,
    NETWORK_DESIGN_CASES,
    PCAP_SAMPLES,
    PRACTICE_CASES,
    PROTOCOL_SOURCES,
    ROUTING_VISUALIZER,
    SECURITY_LABS,
    TCP_CONGESTION_SCENARIOS,
)
from app.data.flow_steps import DATA_FLOW_STEPS, REAL_TCPIP_FLOW_STEPS
from app.data.learning_graph import LEARNING_GRAPH
from app.data.labs import PACKET_SCENARIOS, TROUBLESHOOTING_SCENARIOS
from app.data.osi_layers import OSI_LAYERS
from app.data.extra_quiz_questions import EXTRA_QUIZ_QUESTIONS
from app.data.extra_protocol_details import EXTRA_PROTOCOL_DETAILS
from app.data.protocol_details import PROTOCOL_DETAILS
from app.data.quiz_questions import QUIZ_QUESTIONS
from app.data.reference_pages import CHEATSHEETS, COMPARISONS, CONTENT_MAP, TOOL_GUIDES
from app.data.tcpip_layers import TCPIP_LAYERS
from app.exceptions import DataNotFoundError
from app.schemas.flow import FlowStep
from app.schemas.layer import OsiLayer, TcpipLayer
from app.schemas.quiz import QuizQuestion

logger = logging.getLogger(__name__)

ALL_PROTOCOL_DETAILS = {**PROTOCOL_DETAILS, **EXTRA_PROTOCOL_DETAILS}

_CALC_KEYWORDS = ("计算", "CIDR", "子网", "地址数", "块大小", "前缀", "广播地址", "网络地址")
_PACKET_KEYWORDS = ("抓包", "Wireshark", "过滤", "SYN", "ACK", "TLS", "DNS", "HTTP", "ICMP")
_TROUBLE_KEYWORDS = ("失败", "超时", "refused", "Could not", "verify failed", "排查", "问题")


def _name_to_slug(name: str) -> str:
    """Convert protocol name to URL-safe slug. 'HTTP/HTTPS' -> 'http-https'."""
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def _build_slug_map() -> dict[str, str]:
    """Map slug -> protocol name for all known protocols."""
    m = {_name_to_slug(n): n for n in ALL_PROTOCOL_DETAILS}
    # Aliases: TCP/IP data uses separate names for combined protocols
    _aliases = {
        "http": "HTTP/HTTPS",
        "https": "HTTP/HTTPS",
        "ssl": "SSL/TLS",
        "tls": "SSL/TLS",
        "ascii": "ASCII/UTF-8",
        "utf-8": "ASCII/UTF-8",
        "utf8": "ASCII/UTF-8",
        "jpeg": "JPEG/PNG/GIF",
        "jpg": "JPEG/PNG/GIF",
        "png": "JPEG/PNG/GIF",
        "gif": "JPEG/PNG/GIF",
        "ieee-802": "IEEE 802.x",
        "ieee-802-x": "IEEE 802.x",
        "802-x": "IEEE 802.x",
        "802": "IEEE 802.x",
        "802.1q": "VLAN",
        "802-1q": "VLAN",
        "802.3": "Ethernet",
        "802-3": "Ethernet",
        "802.11": "Wi-Fi",
        "802-11": "Wi-Fi",
        "802.1d": "STP",
        "802-1d": "STP",
        "802.1x": "802.1X",
        "802-1x": "802.1X",
        "802.1p": "802.1p",
        "802-1p": "802.1p",
        "802.1w": "RSTP",
        "802-1w": "RSTP",
        "802.1s": "MSTP",
        "802-1s": "MSTP",
        "rstp": "RSTP",
        "mstp": "MSTP",
        "ethernet-physical-layer": "Ethernet PHY",
        "ethernet-phy": "Ethernet PHY",
        "10base": "10BASE 系列",
        "10base-series": "10BASE 系列",
        "10base-x": "10BASE 系列",
        "10base-t": "10BASE-T",
        "10-base-t": "10BASE-T",
        "10base2": "10BASE2",
        "10-base-2": "10BASE2",
        "10base5": "10BASE5",
        "10-base-5": "10BASE5",
        "10base-fl": "10BASE-FL",
        "10base-f": "10BASE-FL",
        "10-base-fl": "10BASE-FL",
    }
    for slug, name in _aliases.items():
        if slug not in m:
            m[slug] = name
    return m


class DataService:
    """Validates and serves all educational content data.

    On first access, raw dicts are validated through Pydantic models
    and cached for the application lifetime.
    """

    def __init__(self) -> None:
        self._osi_layers: list[OsiLayer] | None = None
        self._tcpip_layers: list[TcpipLayer] | None = None
        self._flow_steps: list[FlowStep] | None = None
        self._real_tcpip_flow_steps: list[FlowStep] | None = None
        self._quiz_questions: list[QuizQuestion] | None = None
        self._slug_map: dict[str, str] = _build_slug_map()

    def _ensure_loaded(self) -> None:
        if self._osi_layers is None:
            logger.info("Validating and loading data models...")
            self._osi_layers = [OsiLayer(**d) for d in OSI_LAYERS]
            self._tcpip_layers = [TcpipLayer(**d) for d in TCPIP_LAYERS]
            self._flow_steps = [FlowStep(**d) for d in DATA_FLOW_STEPS]
            self._real_tcpip_flow_steps = [FlowStep(**d) for d in REAL_TCPIP_FLOW_STEPS]
            self._quiz_questions = [
                QuizQuestion(**_enrich_quiz_question(d))
                for d in QUIZ_QUESTIONS + EXTRA_QUIZ_QUESTIONS
            ]
            logger.info(
                "Loaded: %d OSI layers, %d TCP/IP layers, %d flow steps, %d quiz questions",
                len(self._osi_layers),
                len(self._tcpip_layers),
                len(self._flow_steps),
                len(self._quiz_questions),
            )

    # --- Dict accessors (for templates and JSON API) ---

    def get_osi_layers_dicts(self) -> list[dict]:
        self._ensure_loaded()
        return [layer.model_dump() for layer in self._osi_layers]

    def get_tcpip_layers_dicts(self) -> list[dict]:
        self._ensure_loaded()
        return [layer.model_dump() for layer in self._tcpip_layers]

    def get_flow_steps_dicts(self) -> list[dict]:
        self._ensure_loaded()
        return [step.model_dump() for step in self._flow_steps]

    def get_real_tcpip_flow_steps_dicts(self) -> list[dict]:
        self._ensure_loaded()
        return [step.model_dump() for step in self._real_tcpip_flow_steps]

    def get_flow_steps_by_mode(self, mode: str) -> list[dict]:
        if mode == "real":
            return self.get_real_tcpip_flow_steps_dicts()
        return self.get_flow_steps_dicts()

    def get_quiz_questions_dicts(self) -> list[dict]:
        self._ensure_loaded()
        return [q.model_dump() for q in self._quiz_questions]

    def search(self, query: str, limit: int = 30) -> dict[str, Any]:
        """Search protocol pages, quiz questions, and lab scenarios."""
        self._ensure_loaded()
        q = query.strip().lower()
        if not q:
            return {"query": query, "results": []}

        results: list[dict[str, Any]] = []
        for name, detail in ALL_PROTOCOL_DETAILS.items():
            haystack = " ".join([
                name,
                str(detail.get("summary", "")),
                str(detail.get("what", "")),
                str(detail.get("how", "")),
                " ".join(detail.get("tips", [])),
            ]).lower()
            score = _search_score(q, haystack, name.lower())
            if score:
                results.append({
                    "type": "协议/专题",
                    "title": name,
                    "url": f"/protocol/{_name_to_slug(name)}",
                    "summary": detail.get("summary", ""),
                    "score": score,
                })

        for question in self.get_quiz_questions_dicts():
            haystack = " ".join([
                question["q"],
                question["category"],
                question["explain"],
                " ".join(question["options"]),
                " ".join(question.get("skills", [])),
            ]).lower()
            score = _search_score(q, haystack, question["q"].lower())
            if score:
                results.append({
                    "type": "题目",
                    "title": question["q"],
                    "url": "/quiz",
                    "summary": f"{question['category']} · {question['difficulty']} · {question['qtype']}",
                    "score": score,
                })

        for scenario in PACKET_SCENARIOS + TROUBLESHOOTING_SCENARIOS:
            title = scenario.get("title", "")
            summary = scenario.get("goal") or scenario.get("symptom", "")
            haystack = f"{title} {summary} {scenario.get('id', '')}".lower()
            score = _search_score(q, haystack, title.lower())
            if score:
                results.append({
                    "type": "实验",
                    "title": title,
                    "url": "/packet-lab" if "packets" in scenario else "/troubleshooting",
                    "summary": summary,
                    "score": score,
                })

        advanced_pages = [
            ("专项", "TCP 拥塞控制模拟器", "/tcp-congestion", "cwnd ssthresh 慢启动 拥塞避免 丢包 ECN TCP"),
            ("专项", "真实 PCAP 样例库", "/pcap-library", "DNS NXDOMAIN TCP 重传 TLS Alert HTTP 重定向 Wireshark tcpdump"),
            ("专项", "协议字段解析器", "/field-parser", "IPv4 TCP UDP 头部 字段 偏移 十六进制 flags TTL window"),
            ("专项", "网络设计题模块", "/network-design", "VLAN ACL NAT DMZ 双出口 地址规划 防火墙 路由策略"),
        ]
        for item_type, title, url, summary in advanced_pages:
            haystack = f"{title} {summary}".lower()
            score = _search_score(q, haystack, title.lower())
            if score:
                results.append({
                    "type": item_type,
                    "title": title,
                    "url": url,
                    "summary": summary,
                    "score": score,
                })

        for sample in PCAP_SAMPLES:
            haystack = " ".join([
                sample["title"],
                sample["protocol"],
                sample["symptom"],
                sample["filter"],
                sample["analysis"],
                sample["text"],
            ]).lower()
            score = _search_score(q, haystack, sample["title"].lower())
            if score:
                results.append({
                    "type": "实验",
                    "title": sample["title"],
                    "url": "/pcap-library",
                    "summary": f"{sample['protocol']} · {sample['symptom']}",
                    "score": score,
                })

        for case in NETWORK_DESIGN_CASES:
            haystack = " ".join([
                case["title"],
                " ".join(case["requirements"]),
                " ".join(case["deliverables"]),
                case["reference"],
            ]).lower()
            score = _search_score(q, haystack, case["title"].lower())
            if score:
                results.append({
                    "type": "专项",
                    "title": case["title"],
                    "url": "/network-design",
                    "summary": "网络设计题 · " + "，".join(case["deliverables"][:2]),
                    "score": score,
                })

        results.sort(key=lambda item: item["score"], reverse=True)
        return {"query": query, "results": results[:limit]}

    def search_filtered(self, query: str, content_type: str = "all", difficulty: str = "all", limit: int = 50) -> dict[str, Any]:
        """Search with lightweight filters for page UI/API."""
        base = self.search(query, limit=200)
        results = base["results"]
        if content_type != "all":
            type_map = {
                "protocol": "协议/专题",
                "quiz": "题目",
                "lab": "实验",
                "special": "专项",
            }
            expected = type_map.get(content_type)
            if expected:
                results = [item for item in results if item["type"] == expected]
        if difficulty != "all":
            results = [item for item in results if difficulty in item.get("summary", "")]
        return {"query": query, "results": results[:limit]}

    def get_learning_graph(self) -> dict:
        return LEARNING_GRAPH

    def get_reference_pages(self) -> dict:
        return {
            "tools": TOOL_GUIDES,
            "content_map": CONTENT_MAP,
            "comparisons": COMPARISONS,
            "cheatsheets": CHEATSHEETS,
        }

    def get_advanced_learning(self) -> dict:
        return {
            "practice_cases": PRACTICE_CASES,
            "routing_visualizer": ROUTING_VISUALIZER,
            "ipv6_module": IPV6_MODULE,
            "security_labs": SECURITY_LABS,
            "interview_prompts": INTERVIEW_PROMPTS,
            "tcp_congestion": TCP_CONGESTION_SCENARIOS,
            "pcap_samples": PCAP_SAMPLES,
            "field_parsers": FIELD_PARSERS,
            "network_design_cases": NETWORK_DESIGN_CASES,
        }

    def get_protocol_sources(self, protocol_name: str) -> list[dict[str, str]]:
        return PROTOCOL_SOURCES.get(protocol_name, [])

    def get_content_health(self) -> dict:
        """Return lightweight content consistency checks."""
        self._ensure_loaded()
        protocol_names = set(ALL_PROTOCOL_DETAILS)
        layer_protocols = [proto.name for layer in self._osi_layers for proto in layer.protocols]
        missing_details = [
            name for name in layer_protocols
            if name not in protocol_names and _name_to_slug(name) not in self._slug_map
        ]

        related_missing: list[dict[str, str]] = []
        for name, detail in ALL_PROTOCOL_DETAILS.items():
            for related in detail.get("related", []):
                if related not in protocol_names and _name_to_slug(related) not in self._slug_map:
                    related_missing.append({"source": name, "related": related})

        quiz_categories = sorted({q.category for q in self._quiz_questions})
        topic_slugs = {_name_to_slug(name) for name in protocol_names}
        return {
            "protocol_details": len(protocol_names),
            "layer_protocol_cards": len(layer_protocols),
            "quiz_questions": len(self._quiz_questions),
            "quiz_categories": quiz_categories,
            "packet_scenarios": len(PACKET_SCENARIOS),
            "troubleshooting_scenarios": len(TROUBLESHOOTING_SCENARIOS),
            "missing_detail_pages": missing_details,
            "missing_related_links": related_missing,
            "topic_slugs": sorted(topic_slugs),
            "status": "ok" if not missing_details and not related_missing else "needs_attention",
        }

    # --- Typed accessors (for service layer) ---

    def get_flow_steps(self) -> list[FlowStep]:
        self._ensure_loaded()
        return self._flow_steps  # type: ignore[return-value]

    # --- Protocol detail ---

    def get_protocol_slug(self, name: str) -> str:
        """Convert a protocol name to its URL slug."""
        return _name_to_slug(name)

    def get_protocol_detail(self, slug: str) -> dict:
        """Return protocol teaching data by URL slug, or raise DataNotFoundError."""
        name = self._slug_map.get(slug)
        if name is None:
            raise DataNotFoundError("协议", slug)
        detail = ALL_PROTOCOL_DETAILS.get(name)
        if detail is None:
            raise DataNotFoundError("协议", slug)
        return detail

    def find_protocol_layer(self, slug: str) -> tuple[str | None, str | None]:
        """Return (layer_display_name, back_url) for a given protocol slug."""
        self._ensure_loaded()
        name = self._slug_map.get(slug)
        if name is None:
            return None, "/osi"
        # Try exact match first, then match against combined names
        for layer in self._osi_layers:
            for proto in layer.protocols:
                if proto.name == name or name in proto.name:
                    return f"OSI 第{layer.number}层 · {layer.name}", "/osi"
        for layer in self._tcpip_layers:
            for proto in layer.protocols:
                if proto.name == name or proto.name in name:
                    return f"TCP/IP · {layer.name}", "/tcpip"
        return None, "/osi"


def _enrich_quiz_question(question: dict) -> dict:
    enriched = dict(question)
    text = f"{enriched.get('q', '')} {enriched.get('explain', '')}"
    category = enriched.get("category", "")
    enriched.setdefault("qtype", _infer_question_type(text))
    enriched.setdefault("difficulty", _infer_difficulty(text, category))
    enriched.setdefault("skills", _infer_skills(text, category))
    return enriched


def _infer_question_type(text: str) -> str:
    if any(keyword in text for keyword in _CALC_KEYWORDS):
        return "计算题"
    if any(keyword in text for keyword in _PACKET_KEYWORDS):
        return "抓包判断题"
    if any(keyword in text for keyword in _TROUBLE_KEYWORDS):
        return "排障证据题"
    return "概念题"


def _infer_difficulty(text: str, category: str) -> str:
    if any(keyword in text for keyword in ("BGP", "OSPF", "ECMP", "BDP", "TLS", "QUIC", "DNSSEC", "海明码", "CRC")):
        return "进阶"
    if category in {"子网划分", "路由算法", "排障", "网络性能", "网络安全"}:
        return "进阶"
    return "基础"


def _infer_skills(text: str, category: str) -> list[str]:
    skills = {category}
    mapping = {
        "子网": "子网计算",
        "CIDR": "子网计算",
        "路由": "路由判断",
        "TCP": "传输层分析",
        "UDP": "传输层分析",
        "DNS": "DNS 分析",
        "TLS": "安全分析",
        "HTTP": "Web 分析",
        "Wireshark": "抓包分析",
        "curl": "工具排障",
        "ARP": "接入层分析",
        "DHCP": "接入层分析",
        "NAT": "地址转换",
    }
    for keyword, skill in mapping.items():
        if keyword in text:
            skills.add(skill)
    return sorted(skill for skill in skills if skill)


def _search_score(query: str, haystack: str, title: str) -> int:
    if query in title:
        return 100
    if query in haystack:
        return 50
    terms = [term for term in re.split(r"\s+", query) if term]
    if not terms:
        return 0
    matched = sum(1 for term in terms if term in haystack)
    return matched * 10
