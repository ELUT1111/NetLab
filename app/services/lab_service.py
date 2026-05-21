"""Services for packet, troubleshooting, topology, and protocol-map labs."""

from __future__ import annotations

import ipaddress

from app.data.labs import (
    PACKET_SCENARIOS,
    PROTOCOL_GRAPH,
    TOPOLOGY_LINKS,
    TOPOLOGY_NODES,
    TROUBLESHOOTING_SCENARIOS,
)
from app.exceptions import DataNotFoundError


def get_packet_scenarios() -> list[dict]:
    return PACKET_SCENARIOS


def get_troubleshooting_scenarios() -> list[dict]:
    return TROUBLESHOOTING_SCENARIOS


def get_topology() -> dict:
    return {
        "nodes": TOPOLOGY_NODES,
        "links": TOPOLOGY_LINKS,
        "scenarios": [
            {"title": "同网段交换", "source": "pc-a", "target": "pc-b"},
            {"title": "跨网段 Web", "source": "pc-a", "target": "web"},
            {"title": "跨 VLAN 路由", "source": "pc-a", "target": "pc-c"},
            {"title": "NAT 出口访问", "source": "pc-a", "target": "internet"},
            {"title": "双路由器到 API", "source": "pc-c", "target": "api"},
        ],
    }


def get_protocol_graph() -> dict:
    return PROTOCOL_GRAPH


def simulate_topology_path(source_id: str, target_id: str) -> dict:
    nodes = {node["id"]: node for node in TOPOLOGY_NODES}
    if source_id not in nodes:
        raise DataNotFoundError("topology node", source_id)
    if target_id not in nodes:
        raise DataNotFoundError("topology node", target_id)

    source = nodes[source_id]
    target = nodes[target_id]
    same_subnet = _same_subnet(source.get("ip", ""), target.get("ip", ""))
    path = _path_between(source_id, target_id)
    steps = [
        {
            "title": "确定目标位置",
            "detail": "源主机先用本机 IP、掩码和目标 IP 判断是否同一网段。",
        }
    ]
    if same_subnet:
        steps.extend([
            {"title": "ARP 查询目标 MAC", "detail": "同网段通信直接查询目标主机 MAC 地址。"},
            {"title": "交换机学习源 MAC", "detail": "交换机从入端口学习源 MAC 与端口映射，更新 MAC 地址表。"},
            {"title": "交换机转发帧", "detail": "交换机根据 MAC 地址表把以太网帧转发到目标端口。"},
            {"title": "目标主机接收", "detail": "目标主机解封装以太网帧并交给上层协议处理。"},
        ])
    else:
        steps.extend([
            {"title": "ARP 查询默认网关", "detail": "跨网段通信时，源主机查询默认网关的 MAC 地址。"},
            {"title": "路由器查路由表", "detail": "路由器解封装二层帧，对目的 IP 做最长前缀匹配，确定下一跳和出接口。"},
            {"title": "TTL 与重新封装", "detail": "路由器把 TTL 减 1，重新计算相关校验字段，并使用下一段链路的二层地址重新封装。"},
            {"title": "目标网段交付", "detail": "最后一跳路由器在目标网段内通过二层封装交付。"},
        ])

    return {
        "source": source,
        "target": target,
        "same_subnet": same_subnet,
        "path": path,
        "steps": steps,
        "tables": {
            "arp": _arp_table_for(source, target, same_subnet),
            "mac": [
                {"switch": "SW-A", "mac": "00:11:22:aa:10:20", "port": "Gi0/1"},
                {"switch": "SW-A", "mac": "00:11:22:aa:10:55", "port": "Gi0/2"},
                {"switch": "SW-A", "mac": "00:aa:bb:cc:10:01", "port": "Gi0/24"},
            ],
            "routes": [
                {"prefix": "192.168.10.0/24", "next_hop": "direct", "out": "LAN"},
                {"prefix": "192.168.20.0/24", "next_hop": "R-B", "out": "OSPF"},
                {"prefix": "10.0.0.0/24", "next_hop": "direct", "out": "DMZ"},
                {"prefix": "10.0.1.0/24", "next_hop": "R-B", "out": "OSPF"},
                {"prefix": "0.0.0.0/0", "next_hop": "ISP", "out": "WAN"},
            ],
        },
    }


def _arp_table_for(source: dict, target: dict, same_subnet: bool) -> list[dict]:
    if same_subnet:
        return [
            {"ip": target.get("ip", "").split("/")[0], "mac": "00:11:22:aa:10:55", "note": "目标主机 MAC"},
        ]
    return [
        {"ip": source.get("gateway", ""), "mac": "00:aa:bb:cc:10:01", "note": "默认网关 MAC"},
    ]


def _same_subnet(source_ip: str, target_ip: str) -> bool:
    try:
        source_interface = ipaddress.ip_interface(source_ip)
        target_interface = ipaddress.ip_interface(target_ip)
    except ValueError:
        return False
    if source_interface.version != 4 or target_interface.version != 4:
        return False
    return target_interface.ip in source_interface.network


def _path_between(source_id: str, target_id: str) -> list[str]:
    graph: dict[str, list[str]] = {}
    for link in TOPOLOGY_LINKS:
        graph.setdefault(link["source"], []).append(link["target"])
        graph.setdefault(link["target"], []).append(link["source"])

    queue: list[tuple[str, list[str]]] = [(source_id, [source_id])]
    visited = {source_id}
    while queue:
        current, path = queue.pop(0)
        if current == target_id:
            return path
        for next_node in graph.get(current, set()):
            if next_node not in visited:
                visited.add(next_node)
                queue.append((next_node, path + [next_node]))
    return [source_id, target_id]
