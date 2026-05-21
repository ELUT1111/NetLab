"""IPv4 subnet calculation helpers."""

from __future__ import annotations

import ipaddress
import random

from app.exceptions import AppError


class SubnetInputError(AppError):
    """Raised when a CIDR expression cannot be calculated."""

    def __init__(self, cidr: str):
        super().__init__(
            message=f"Invalid IPv4 CIDR expression: {cidr}",
            status_code=400,
        )


def calculate_ipv4_subnet(cidr: str) -> dict[str, str | int | list[str]]:
    """Calculate common IPv4 subnet fields from an address/prefix string."""
    try:
        interface = ipaddress.ip_interface(cidr.strip())
    except ValueError as exc:
        raise SubnetInputError(cidr) from exc

    if interface.version != 4:
        raise SubnetInputError(cidr)

    network = interface.network
    total_addresses = network.num_addresses
    prefix_length = network.prefixlen
    host_bits = 32 - prefix_length
    usable_hosts = max(total_addresses - 2, 0) if prefix_length < 31 else total_addresses
    hosts = list(network.hosts())
    usable_range = "无普通主机范围"
    if hosts:
        usable_range = f"{hosts[0]} - {hosts[-1]}"

    return {
        "input": str(interface),
        "ip": str(interface.ip),
        "prefix_length": prefix_length,
        "subnet_mask": str(network.netmask),
        "wildcard_mask": str(network.hostmask),
        "network_address": str(network.network_address),
        "broadcast_address": str(network.broadcast_address),
        "first_usable": str(hosts[0]) if hosts else "",
        "last_usable": str(hosts[-1]) if hosts else "",
        "usable_range": usable_range,
        "total_addresses": total_addresses,
        "usable_hosts": usable_hosts,
        "host_bits": host_bits,
        "is_private": interface.ip.is_private,
        "binary_ip": _format_binary(interface.ip),
        "binary_mask": _format_binary(network.netmask),
        "explain": _build_explanation(interface, network, total_addresses, usable_hosts),
    }


def generate_subnet_practice() -> dict[str, str | int | list[str]]:
    """Create a small random IPv4 subnet exercise and its answer."""
    prefixes = [24, 25, 26, 27, 28, 29, 30]
    prefix = random.choice(prefixes)
    third_octet = random.randint(0, 30)
    host_octet = random.randint(1, 254)
    cidr = f"192.168.{third_octet}.{host_octet}/{prefix}"
    result = calculate_ipv4_subnet(cidr)
    return {
        "question": f"计算 {cidr} 的网络地址、广播地址和可用主机范围。",
        "cidr": cidr,
        "answer": result,
    }


def generate_route_practice() -> dict[str, object]:
    """Create a longest-prefix-match routing exercise."""
    routes = [
        {"prefix": "10.0.0.0/8", "next_hop": "R1"},
        {"prefix": "10.20.0.0/16", "next_hop": "R2"},
        {"prefix": "10.20.7.0/24", "next_hop": "R3"},
        {"prefix": "10.20.7.128/25", "next_hop": "R4"},
        {"prefix": "172.16.0.0/12", "next_hop": "R5"},
        {"prefix": "0.0.0.0/0", "next_hop": "Default Gateway"},
    ]
    candidates = [
        "10.20.7.129",
        "10.20.7.37",
        "10.99.1.8",
        "172.16.9.10",
        "8.8.8.8",
    ]
    destination = random.choice(candidates)
    ip = ipaddress.ip_address(destination)
    matches = [
        route for route in routes
        if ip in ipaddress.ip_network(route["prefix"])
    ]
    best = max(matches, key=lambda route: ipaddress.ip_network(route["prefix"]).prefixlen)
    return {
        "question": f"目的地址 {destination} 应匹配哪条路由？",
        "destination": destination,
        "routes": routes,
        "matches": matches,
        "answer": best,
        "explain": f"{destination} 可匹配 {', '.join(route['prefix'] for route in matches)}，其中 {best['prefix']} 前缀最长，所以下一跳是 {best['next_hop']}。",
    }


def _format_binary(address: ipaddress.IPv4Address) -> str:
    return ".".join(f"{octet:08b}" for octet in address.packed)


def _build_explanation(
    interface: ipaddress.IPv4Interface,
    network: ipaddress.IPv4Network,
    total_addresses: int,
    usable_hosts: int,
) -> str:
    return (
        f"{interface} 属于 {network}。/{network.prefixlen} 表示前 {network.prefixlen} 位是网络位，"
        f"剩余 {32 - network.prefixlen} 位是主机位；该网段共有 {total_addresses} 个地址，"
        f"普通可用主机数为 {usable_hosts}。"
    )
