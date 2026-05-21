"""Structured learning roadmap for the networking study site."""

ROADMAP_STAGES = [
    {
        "title": "1. 网络基础",
        "goal": "先建立通信对象、分层、封装、地址和端口的基本心智模型。",
        "topics": [
            "主机、链路、交换机、路由器、网关",
            "OSI 模型与 TCP/IP 模型的差异",
            "PDU、封装、解封装、MTU",
            "MAC 地址、IP 地址、端口号、套接字",
        ],
        "practice": [
            "画出从浏览器访问网站到收到响应的分层路径",
            "解释 IP 地址和端口号分别解决什么问题",
        ],
        "links": ["/osi", "/tcpip", "/flow"],
    },
    {
        "title": "2. 接入局域网",
        "goal": "理解一台电脑如何拿到网络配置，并在局域网里找到下一跳。",
        "topics": [
            "以太网帧、交换机转发表、广播域与冲突域",
            "ARP 请求/应答、ARP 缓存、默认网关 MAC",
            "DHCP DORA、租约、DHCP Relay",
            "VLAN、Trunk、STP/RSTP",
        ],
        "practice": [
            "说明新电脑接入网络后 DHCP 和 ARP 的先后关系",
            "判断跨网段通信时 ARP 查询的是目标主机还是网关",
        ],
        "links": ["/protocol/ethernet", "/protocol/arp", "/protocol/dhcp", "/protocol/vlan", "/protocol/wi-fi-advanced"],
    },
    {
        "title": "3. IP 编址与路由",
        "goal": "掌握子网划分、路由表匹配和跨网络转发，这是网络学习的核心基础。",
        "topics": [
            "IPv4 地址结构、私有地址、公网地址",
            "子网掩码、CIDR、网络地址、广播地址",
            "默认路由、最长前缀匹配、TTL",
            "NAT/PAT、IPv6 基础、ICMP 与 traceroute",
            "路由算法、性能指标与路径瓶颈",
        ],
        "practice": [
            "计算 192.168.10.37/27 的网络地址、广播地址和可用主机范围",
            "根据多条路由判断数据包下一跳",
        ],
        "links": ["/subnetting", "/protocol/ip", "/protocol/icmp", "/protocol/nat", "/protocol/routing-algorithms", "/protocol/performance-troubleshooting"],
    },
    {
        "title": "4. 传输层",
        "goal": "理解进程到进程通信、可靠传输、拥塞控制和 UDP 的适用场景。",
        "topics": [
            "TCP 三次握手、四次挥手、状态机",
            "序列号、确认号、重传、滑动窗口",
            "流量控制与拥塞控制的区别",
            "UDP、SCTP、端口复用与 NAT 穿越",
        ],
        "practice": [
            "解释 SYN、ACK、FIN、RST 各自出现在什么场景",
            "对比视频会议、文件下载、DNS 查询为什么选择不同传输协议",
        ],
        "links": ["/protocol/tcp", "/protocol/udp", "/protocol/sctp"],
    },
    {
        "title": "5. 应用层与现代 Web",
        "goal": "把 DNS、TLS、HTTP 和浏览器请求链路串起来，理解真实互联网访问过程。",
        "topics": [
            "DNS 递归/迭代解析、缓存、TTL、常见记录类型",
            "TLS 证书链、握手、会话恢复、SNI",
            "HTTP/1.1、HTTP/2、HTTP/3、QUIC",
            "Cookie、缓存、代理、CDN、负载均衡",
            "Anycast、QUIC、服务网格与边缘分发",
        ],
        "practice": [
            "按时间顺序描述访问 https://example.com 的 DNS、TCP、TLS、HTTP 步骤",
            "解释 301、304、401、403、404、502、504 的常见含义",
        ],
        "links": ["/protocol/dns", "/protocol/ssl-tls", "/protocol/http-https", "/protocol/modern-web-networking"],
    },
    {
        "title": "6. 安全与排障",
        "goal": "能用工具定位 DNS、连通性、端口、TLS 和 HTTP 层的问题。",
        "topics": [
            "ping、traceroute、nslookup/dig、curl、netstat/ss",
            "Wireshark 过滤表达式与分层分析",
            "防火墙、ACL、安全组、VPN",
            "ARP 欺骗、DNS 劫持、SYN flood、DDoS",
            "零信任、DNSSEC、证书链、常用命令工具",
        ],
        "practice": [
            "用 curl 区分 DNS 失败、TCP 失败、TLS 失败和 HTTP 失败",
            "写出常用 Wireshark 过滤器：dns、tcp.port==443、ip.addr==x.x.x.x",
        ],
        "links": ["/quiz", "/protocol/network-security", "/protocol/network-tools"],
    },
]

CHECKPOINTS = [
    "能解释同一网段和跨网段通信的完整封装过程",
    "能独立完成 /24、/27、/30 等常见 CIDR 计算",
    "能根据路由表做最长前缀匹配",
    "能读懂基础 TCP、DNS、TLS、HTTP 抓包",
    "能用常见命令定位网络故障发生在哪一层",
]
