"""Reference pages for tools, maps, comparisons, and cheat sheets."""

TOOL_GUIDES = [
    {
        "name": "ping",
        "purpose": "验证基础三层可达性、RTT 和丢包。",
        "commands": ["ping 8.8.8.8", "ping -n 20 example.com", "ping -f -l 1472 目标IP"],
        "signals": ["能否收到 Echo Reply", "平均 RTT", "丢包率", "大包 DF 是否失败"],
        "next": ["/protocol/icmp", "/protocol/performance-troubleshooting"],
    },
    {
        "name": "traceroute / tracert",
        "purpose": "观察路径跳点和大致延迟分布。",
        "commands": ["tracert example.com", "traceroute example.com", "mtr example.com"],
        "signals": ["在哪一跳开始超时", "路径是否绕路", "某跳丢包是否延续到后续跳"],
        "next": ["/protocol/icmp", "/protocol/routing-algorithms"],
    },
    {
        "name": "dig / nslookup",
        "purpose": "查询 DNS 记录、TTL、权威服务器和解析器行为。",
        "commands": ["nslookup example.com", "dig example.com A", "dig example.com @8.8.8.8"],
        "signals": ["记录类型", "TTL", "NXDOMAIN", "SERVFAIL", "解析器差异"],
        "next": ["/protocol/dns"],
    },
    {
        "name": "curl",
        "purpose": "分解 DNS、TCP、TLS、HTTP 整条 Web 链路。",
        "commands": ["curl -v https://example.com", "curl -I https://example.com", "curl -w \"%{time_namelookup} %{time_connect} %{time_appconnect} %{time_starttransfer} %{time_total}\\n\" https://example.com"],
        "signals": ["状态码", "重定向", "证书错误", "连接耗时", "首字节时间"],
        "next": ["/protocol/http-https", "/protocol/ssl-tls", "/protocol/network-tools"],
    },
    {
        "name": "tcpdump / Wireshark",
        "purpose": "获得报文级证据，验证真实发生的协议交互。",
        "commands": ["tcpdump -i eth0 host 1.1.1.1", "tcpdump -nn port 53", "Wireshark: tcp.analysis.retransmission"],
        "signals": ["SYN 是否发出", "是否收到响应", "重传/乱序", "TLS Alert", "DNS 返回码"],
        "next": ["/packet-lab", "/protocol/network-tools"],
    },
    {
        "name": "ss / netstat",
        "purpose": "查看本机监听端口、连接状态和进程关联。",
        "commands": ["ss -lntp", "netstat -ano | findstr :443", "ss -s"],
        "signals": ["LISTEN 端口", "ESTABLISHED/TIME_WAIT", "连接数量", "本地端口耗尽"],
        "next": ["/protocol/tcp", "/troubleshooting"],
    },
]

CONTENT_MAP = [
    {"group": "基础模型", "links": [("/roadmap", "学习路线"), ("/osi", "OSI 七层"), ("/tcpip", "TCP/IP 四层"), ("/flow", "数据流模拟")]},
    {"group": "接入与交换", "links": [("/protocol/ethernet", "Ethernet"), ("/protocol/arp", "ARP"), ("/protocol/dhcp", "DHCP"), ("/protocol/vlan", "VLAN"), ("/protocol/wi-fi-advanced", "Wi-Fi Advanced")]},
    {"group": "路由与地址", "links": [("/subnetting", "子网划分"), ("/protocol/ipv4", "IPv4"), ("/ipv6", "IPv6 专区"), ("/protocol/ipv6", "IPv6 协议"), ("/routing-visualizer", "路由算法可视化"), ("/protocol/routing-algorithms", "路由算法专题"), ("/protocol/nat", "NAT")]},
    {"group": "传输与性能", "links": [("/protocol/tcp", "TCP"), ("/tcp-congestion", "TCP 拥塞控制模拟"), ("/protocol/udp", "UDP"), ("/protocol/traffic-shaping-congestion-control", "流量整形与拥塞控制"), ("/protocol/performance-troubleshooting", "性能排查")]},
    {"group": "Web 与安全", "links": [("/protocol/dns", "DNS"), ("/protocol/ssl-tls", "TLS"), ("/protocol/http-https", "HTTP/HTTPS"), ("/protocol/modern-web-networking", "现代网络架构"), ("/protocol/network-security", "网络安全"), ("/security-labs", "安全专题实验")]},
    {"group": "实验与复盘", "links": [("/practice-cases", "综合实战"), ("/network-design", "网络设计题"), ("/packet-lab", "抓包实验"), ("/pcap-library", "PCAP 样例库"), ("/field-parser", "协议字段解析器"), ("/troubleshooting", "排障训练"), ("/topology", "拓扑模拟"), ("/quiz", "知识测验"), ("/exam-mode", "考试面试"), ("/tools", "命令工具")]},
]

COMPARISONS = [
    {"title": "流量控制 vs 拥塞控制", "left": "保护接收方缓冲区，核心字段是接收窗口。", "right": "保护网络路径容量，核心状态是 cwnd、ssthresh、丢包/ECN 反馈。", "link": "/protocol/traffic-shaping-congestion-control"},
    {"title": "NAT vs 反向代理", "left": "NAT 改写三/四层地址和端口，通常不理解 HTTP 语义。", "right": "反向代理终止或转发应用请求，可按 Host、路径、Header 做路由。", "link": "/protocol/modern-web-networking"},
    {"title": "交换机 vs 路由器", "left": "交换机按 MAC 表转发帧，工作在二层广播域内。", "right": "路由器按路由表转发 IP 包，连接不同网段。", "link": "/topology"},
    {"title": "TLS vs HTTPS", "left": "TLS 是安全层，提供加密、认证、完整性。", "right": "HTTPS 是 HTTP over TLS，仍然是应用层请求响应语义。", "link": "/protocol/ssl-tls"},
    {"title": "递归 DNS vs 迭代 DNS", "left": "递归解析器替客户端查到底并返回最终答案。", "right": "迭代查询逐级返回下一步应该询问的服务器。", "link": "/protocol/dns"},
    {"title": "整形 Shaping vs 限速 Policing", "left": "整形通常先排队再平滑发出，增加可控延迟。", "right": "限速常直接丢弃或标记超额流量。", "link": "/protocol/traffic-shaping-congestion-control"},
]

CHEATSHEETS = [
    {
        "title": "常见端口",
        "rows": [
            ("DNS", "53/UDP,TCP", "域名解析"),
            ("HTTP", "80/TCP", "明文 Web"),
            ("HTTPS", "443/TCP,UDP", "TLS Web / QUIC"),
            ("SSH", "22/TCP", "远程登录和 SFTP"),
            ("DHCP", "67/68 UDP", "地址分配"),
            ("BGP", "179/TCP", "域间路由"),
        ],
    },
    {
        "title": "Wireshark 过滤器",
        "rows": [
            ("dns", "DNS 查询和响应", "解析问题"),
            ("arp", "ARP 请求/应答", "MAC 解析和冲突"),
            ("tcp.flags.syn == 1", "TCP SYN", "连接建立"),
            ("tcp.analysis.retransmission", "TCP 重传", "性能问题"),
            ("tls.handshake", "TLS 握手", "证书和协商"),
            ("icmp", "ICMP", "ping/traceroute"),
        ],
    },
    {
        "title": "子网速查",
        "rows": [
            ("/24", "255.255.255.0", "254 可用主机"),
            ("/25", "255.255.255.128", "126 可用主机"),
            ("/26", "255.255.255.192", "62 可用主机"),
            ("/27", "255.255.255.224", "30 可用主机"),
            ("/28", "255.255.255.240", "14 可用主机"),
            ("/30", "255.255.255.252", "2 可用主机"),
        ],
    },
    {
        "title": "curl 时间字段",
        "rows": [
            ("time_namelookup", "DNS 耗时", "解析慢"),
            ("time_connect", "TCP 建连耗时", "网络/防火墙"),
            ("time_appconnect", "TLS 耗时", "证书/握手"),
            ("time_starttransfer", "首字节时间", "后端或代理慢"),
            ("time_total", "总耗时", "整体体验"),
        ],
    },
]
