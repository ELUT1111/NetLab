"""Advanced learning modules for practice, visualization, IPv6, security, and exams."""

PRACTICE_CASES = [
    {
        "id": "web-unreachable",
        "title": "网站打不开端到端排障",
        "scenario": "用户反馈 https://shop.example 无法访问，其他网站正常。",
        "goal": "按 DNS、路由、TCP、TLS、HTTP 顺序收敛证据。",
        "signals": ["nslookup 返回 NXDOMAIN", "ping 网关正常", "curl -v 停在 DNS 阶段"],
        "tasks": [
            "判断故障首先出现在哪一层。",
            "写出最少 3 条验证命令。",
            "给出临时绕过和长期修复方案。",
        ],
        "answer": "首要故障在 DNS 解析。先比较本地解析器与公共解析器，再检查权威记录、缓存 TTL 和最近变更。",
        "links": ["/tools", "/protocol/dns", "/troubleshooting"],
    },
    {
        "id": "branch-network",
        "title": "分支办公室 VLAN 与路由规划",
        "scenario": "一个分支有办公、访客、服务器三个网段，需要互访控制和 Internet 出口。",
        "goal": "把地址规划、VLAN、三层网关、默认路由和访问控制串起来。",
        "signals": ["办公网需要访问服务器", "访客网只能访问 Internet", "服务器网禁止主动访问办公终端"],
        "tasks": [
            "为三个 VLAN 分配 /24 网段。",
            "写出默认网关和静态路由设计。",
            "说明 ACL 应放在靠近源还是靠近目标的位置。",
        ],
        "answer": "按安全域拆分 VLAN，在三层设备上做网关和默认路由；访客限制应靠近访客源侧，服务器访问策略按最小权限放行。",
        "links": ["/subnetting", "/topology", "/protocol/vlan"],
    },
    {
        "id": "slow-api",
        "title": "API 首字节时间过高定位",
        "scenario": "客户端能连上 API，但 time_starttransfer 明显升高。",
        "goal": "区分 DNS、TCP、TLS、网络传输和后端处理耗时。",
        "signals": ["time_connect 正常", "time_appconnect 正常", "time_starttransfer 高", "抓包无明显重传"],
        "tasks": [
            "解释 curl 各时间字段。",
            "判断瓶颈更可能在网络还是应用后端。",
            "给出下一步观测指标。",
        ],
        "answer": "连接和 TLS 正常且无重传时，首字节慢更偏向后端处理、代理排队或数据库依赖；继续看网关日志、上游耗时和服务端 tracing。",
        "links": ["/cheatsheets", "/protocol/performance-troubleshooting", "/protocol/modern-web-networking"],
    },
]

ROUTING_VISUALIZER = {
    "nodes": ["A", "B", "C", "D", "E", "F"],
    "edges": [
        {"source": "A", "target": "B", "cost": 2},
        {"source": "A", "target": "C", "cost": 5},
        {"source": "B", "target": "C", "cost": 1},
        {"source": "B", "target": "D", "cost": 2},
        {"source": "C", "target": "E", "cost": 3},
        {"source": "D", "target": "E", "cost": 1},
        {"source": "D", "target": "F", "cost": 4},
        {"source": "E", "target": "F", "cost": 2},
    ],
    "concepts": [
        "Dijkstra 适合理解 OSPF/IS-IS 的链路状态最短路径计算。",
        "距离向量强调邻居之间交换距离表，典型风险是环路和收敛慢。",
        "BGP 路径选择不是单纯最短路径，而是策略优先。",
    ],
}

IPV6_MODULE = {
    "sections": [
        {
            "title": "地址与前缀",
            "points": [
                "IPv6 地址为 128 位，常用 /64 作为单个二层网段前缀。",
                "全局单播地址通常以 2000::/3 开头，链路本地地址使用 fe80::/10。",
                "压缩规则只能使用一次 ::，每段前导 0 可省略。",
            ],
        },
        {
            "title": "SLAAC 与 DHCPv6",
            "points": [
                "主机通过 RS/RA 获得前缀、默认网关和自动配置参数。",
                "SLAAC 可自动生成地址，DHCPv6 可补充 DNS 等配置。",
                "M/O 标志位决定主机是否使用 DHCPv6 获取地址或其他参数。",
            ],
        },
        {
            "title": "NDP 与排障",
            "points": [
                "NDP 代替 IPv4 ARP，使用 Neighbor Solicitation/Advertisement。",
                "排障常看 ip -6 addr、ip -6 route、ping -6、抓 ICMPv6。",
                "IPv6 依赖 ICMPv6，粗暴阻断会破坏 PMTUD 和邻居发现。",
            ],
        },
    ],
    "labs": [
        {"task": "压缩 2001:0db8:0000:0000:0000:ff00:0042:8329", "answer": "2001:db8::ff00:42:8329"},
        {"task": "判断 fe80::1 的作用域", "answer": "链路本地，只在同一链路有效。"},
        {"task": "解释为什么 IPv6 常见网段是 /64", "answer": "SLAAC、NDP 和接口标识符设计通常要求 /64。"},
    ],
}

SECURITY_LABS = [
    {
        "id": "tls-chain",
        "title": "TLS 证书链验证",
        "scenario": "浏览器提示 certificate verify failed。",
        "checks": ["证书是否过期", "主机名是否匹配 SAN", "中间证书是否完整", "系统信任根是否存在"],
        "commands": ["curl -v https://example.com", "openssl s_client -connect example.com:443 -servername example.com"],
        "conclusion": "证书链问题要先区分过期、域名不匹配、链不完整和客户端信任库问题。",
    },
    {
        "id": "dnssec",
        "title": "DNSSEC 验证失败",
        "scenario": "部分解析器返回 SERVFAIL，部分解析器可解析。",
        "checks": ["DS/DNSKEY 是否匹配", "RRSIG 是否过期", "父区委派是否正确", "解析器是否启用验证"],
        "commands": ["dig +dnssec example.com", "dig DS example.com", "dig DNSKEY example.com"],
        "conclusion": "DNSSEC 故障常表现为验证型解析器 SERVFAIL，非验证解析器可能仍返回记录。",
    },
    {
        "id": "firewall-policy",
        "title": "防火墙策略验证",
        "scenario": "办公网能访问 443，但访问数据库 5432 超时。",
        "checks": ["目标服务是否监听", "路径是否可达", "策略是否按源/目标/端口放行", "是否存在回程路由"],
        "commands": ["nc -vz db.internal 5432", "tracert db.internal", "ss -lntp"],
        "conclusion": "策略排障不能只看正向放行，还要确认目标监听、回程路由和中间设备日志。",
    },
]

INTERVIEW_PROMPTS = [
    {
        "question": "TCP 三次握手为什么不是两次？",
        "answer": "三次握手让双方都确认自己的发送和接收能力，也避免旧连接请求造成半开连接混乱。",
        "topic": "TCP",
    },
    {
        "question": "交换机和路由器的核心差异是什么？",
        "answer": "交换机在二层按 MAC 表转发帧，路由器在三层按路由表转发 IP 包并连接不同网段。",
        "topic": "交换与路由",
    },
    {
        "question": "HTTPS 慢应该如何分层定位？",
        "answer": "先拆 DNS、TCP connect、TLS appconnect、TTFB、total，再结合抓包重传和服务端日志判断瓶颈。",
        "topic": "Web 排障",
    },
    {
        "question": "IPv6 为什么不能简单禁用 ICMPv6？",
        "answer": "IPv6 的邻居发现、路由器通告和路径 MTU 发现都依赖 ICMPv6，禁用会破坏基础连通性。",
        "topic": "IPv6",
    },
]

TCP_CONGESTION_SCENARIOS = [
    {
        "id": "reno-loss",
        "title": "TCP Reno 丢包恢复",
        "initial_cwnd": 1,
        "ssthresh": 16,
        "rounds": 18,
        "loss_rounds": [9, 15],
        "ecn_rounds": [],
        "note": "慢启动到达阈值后进入拥塞避免；丢包时 ssthresh 折半，cwnd 回落。",
    },
    {
        "id": "ecn-mark",
        "title": "ECN 提前反馈",
        "initial_cwnd": 2,
        "ssthresh": 20,
        "rounds": 16,
        "loss_rounds": [],
        "ecn_rounds": [8, 13],
        "note": "ECN 表示路径拥塞但未必丢包，发送端降低窗口以避免队列继续堆积。",
    },
]

PCAP_SAMPLES = [
    {
        "id": "dns-nxdomain",
        "title": "DNS NXDOMAIN",
        "protocol": "DNS",
        "symptom": "域名不存在或记录被删除。",
        "filter": "dns.flags.rcode == 3",
        "text": "\n".join([
            "0.000000 IP 192.168.1.10.53211 > 8.8.8.8.53: UDP, DNS query A missing.example",
            "0.031200 IP 8.8.8.8.53 > 192.168.1.10.53211: UDP, DNS response NXDOMAIN",
        ]),
        "analysis": "请求已到达解析器并收到响应，问题不是网络不可达，而是 DNS 记录不存在或权威侧返回不存在。",
    },
    {
        "id": "tcp-retransmission",
        "title": "TCP 重传",
        "protocol": "TCP",
        "symptom": "下载慢、首字节后吞吐下降。",
        "filter": "tcp.analysis.retransmission",
        "text": "\n".join([
            "1.000000 IP 10.0.0.5.51515 > 203.0.113.10.443: Flags [P.], seq 1000:2460, ack 900",
            "1.300000 IP 10.0.0.5.51515 > 203.0.113.10.443: Flags [P.], seq 1000:2460, ack 900, retransmission",
            "1.420000 IP 203.0.113.10.443 > 10.0.0.5.51515: Flags [.], ack 2460",
        ]),
        "analysis": "同一段数据重复发送，说明发送端没有及时收到 ACK。继续看丢包、队列拥塞、无线链路质量或中间设备限速。",
    },
    {
        "id": "tls-alert",
        "title": "TLS Alert",
        "protocol": "TLS",
        "symptom": "HTTPS 连接建立失败。",
        "filter": "tls.alert_message",
        "text": "\n".join([
            "2.000000 IP 192.168.1.20.51900 > 198.51.100.20.443: TLSv1.3 Client Hello, SNI api.example",
            "2.040000 IP 198.51.100.20.443 > 192.168.1.20.51900: TLSv1.3 Alert, Level Fatal, Description Unknown CA",
        ]),
        "analysis": "TCP 已建立，TLS 阶段失败。重点检查证书链、客户端信任根、SNI 和中间证书配置。",
    },
    {
        "id": "http-redirect",
        "title": "HTTP 重定向链",
        "protocol": "HTTP",
        "symptom": "页面访问多跳后才加载。",
        "filter": "http.response.code >= 300 && http.response.code < 400",
        "text": "\n".join([
            "3.000000 GET http://example.com/ HTTP/1.1",
            "3.050000 HTTP/1.1 301 Moved Permanently Location: https://www.example.com/",
            "3.180000 GET https://www.example.com/ HTTP/2",
            "3.240000 HTTP/2 200 OK",
        ]),
        "analysis": "应用层存在跳转链。优化方向是合并重定向、预置 HTTPS canonical 域名、检查 HSTS 与代理规则。",
    },
]

FIELD_PARSERS = {
    "ipv4": {
        "title": "IPv4 头部",
        "sample": "45 00 00 3c 1c 46 40 00 40 06 b1 e6 c0 a8 01 0a 5d b8 d8 22",
        "fields": [
            {"name": "Version/IHL", "offset": 0, "size": 1, "desc": "高 4 位版本号，低 4 位头部长度。"},
            {"name": "Total Length", "offset": 2, "size": 2, "desc": "整个 IP 包长度。"},
            {"name": "Identification", "offset": 4, "size": 2, "desc": "分片重组标识。"},
            {"name": "TTL", "offset": 8, "size": 1, "desc": "每经过一跳递减。"},
            {"name": "Protocol", "offset": 9, "size": 1, "desc": "上层协议，6 表示 TCP，17 表示 UDP。"},
            {"name": "Source", "offset": 12, "size": 4, "desc": "源 IPv4 地址。"},
            {"name": "Destination", "offset": 16, "size": 4, "desc": "目的 IPv4 地址。"},
        ],
    },
    "tcp": {
        "title": "TCP 头部",
        "sample": "c9 3b 01 bb 00 00 03 e8 00 00 00 00 50 02 fa f0 91 7c 00 00",
        "fields": [
            {"name": "Source Port", "offset": 0, "size": 2, "desc": "源端口。"},
            {"name": "Destination Port", "offset": 2, "size": 2, "desc": "目的端口。"},
            {"name": "Sequence Number", "offset": 4, "size": 4, "desc": "序列号。"},
            {"name": "Acknowledgment", "offset": 8, "size": 4, "desc": "确认号。"},
            {"name": "Flags", "offset": 13, "size": 1, "desc": "SYN/ACK/FIN/RST/PSH/URG/ECE/CWR 标志。"},
            {"name": "Window", "offset": 14, "size": 2, "desc": "接收窗口。"},
        ],
    },
    "udp": {
        "title": "UDP 头部",
        "sample": "c0 01 00 35 00 24 1a 2b",
        "fields": [
            {"name": "Source Port", "offset": 0, "size": 2, "desc": "源端口。"},
            {"name": "Destination Port", "offset": 2, "size": 2, "desc": "目的端口。"},
            {"name": "Length", "offset": 4, "size": 2, "desc": "UDP 头部加数据总长度。"},
            {"name": "Checksum", "offset": 6, "size": 2, "desc": "校验和。"},
        ],
    },
}

NETWORK_DESIGN_CASES = [
    {
        "id": "campus-vlan",
        "title": "小型园区网设计",
        "requirements": ["办公区 120 台终端", "访客区 80 台终端", "服务器区 20 台", "访客禁止访问内网"],
        "deliverables": ["VLAN 与网段规划", "默认网关位置", "ACL 放置位置", "出口 NAT 策略"],
        "reference": "办公区 /25、访客区 /25、服务器区 /27；三层交换或路由器做网关；访客 ACL 靠近源侧；出口统一 NAT。",
    },
    {
        "id": "dual-isp",
        "title": "双出口容灾",
        "requirements": ["主 ISP 高带宽", "备 ISP 低带宽", "内部业务需要稳定访问 SaaS", "故障时自动切换"],
        "deliverables": ["默认路由策略", "健康检查方式", "NAT 与回程一致性", "监控指标"],
        "reference": "主备默认路由结合链路探测；切换时同步 NAT/策略路由；监控 RTT、丢包、DNS 和 SaaS 可达性。",
    },
    {
        "id": "dmz-api",
        "title": "DMZ API 发布",
        "requirements": ["公网访问 HTTPS API", "数据库不暴露公网", "需要日志审计", "证书自动续期"],
        "deliverables": ["反向代理位置", "防火墙策略", "TLS 终止方案", "日志与监控"],
        "reference": "公网只暴露反向代理 443；代理到 DMZ API；数据库仅允许 API 源地址访问；证书由代理自动续期并记录访问日志。",
    },
]

PROTOCOL_SOURCES = {
    "TCP": [
        {"title": "RFC 9293 - Transmission Control Protocol", "url": "https://www.rfc-editor.org/rfc/rfc9293"},
        {"title": "RFC 5681 - TCP Congestion Control", "url": "https://www.rfc-editor.org/rfc/rfc5681"},
    ],
    "UDP": [{"title": "RFC 768 - User Datagram Protocol", "url": "https://www.rfc-editor.org/rfc/rfc768"}],
    "IPv4": [{"title": "RFC 791 - Internet Protocol", "url": "https://www.rfc-editor.org/rfc/rfc791"}],
    "IPv6": [{"title": "RFC 8200 - IPv6 Specification", "url": "https://www.rfc-editor.org/rfc/rfc8200"}],
    "DNS": [{"title": "RFC 1035 - Domain Names Implementation", "url": "https://www.rfc-editor.org/rfc/rfc1035"}],
    "HTTP/HTTPS": [{"title": "RFC 9110 - HTTP Semantics", "url": "https://www.rfc-editor.org/rfc/rfc9110"}],
    "SSL/TLS": [{"title": "RFC 8446 - TLS 1.3", "url": "https://www.rfc-editor.org/rfc/rfc8446"}],
    "QUIC": [{"title": "RFC 9000 - QUIC", "url": "https://www.rfc-editor.org/rfc/rfc9000"}],
    "BGP": [{"title": "RFC 4271 - Border Gateway Protocol 4", "url": "https://www.rfc-editor.org/rfc/rfc4271"}],
    "OSPF": [{"title": "RFC 2328 - OSPF Version 2", "url": "https://www.rfc-editor.org/rfc/rfc2328"}],
}
