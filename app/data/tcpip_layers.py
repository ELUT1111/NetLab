"""TCP/IP 4-layer model raw data."""

TCPIP_LAYERS = [
    {
        "number": 4,
        "name": "应用层",
        "name_en": "Application Layer",
        "pdu": "数据 (Data)",
        "icon": "🌐",
        "color": "#e74c3c",
        "function": "对应OSI的应用层+表示层+会话层。包含所有高层协议，直接为用户应用提供网络服务。",
        "key_concepts": [
            "合并了OSI的前三层功能",
            "包含HTTP, FTP, SMTP, DNS, SSH等协议",
            "数据格式化、加密、会话管理都在此层",
            "应用开发者主要与此层交互"
        ],
        "osi_mapping": "对应OSI第7/6/5层（应用层+表示层+会话层）",
        "protocols": [
            {"name": "HTTP", "port": "80", "desc": "超文本传输协议"},
            {"name": "HTTPS", "port": "443", "desc": "安全超文本传输协议"},
            {"name": "FTP", "port": "20/21", "desc": "文件传输协议"},
            {"name": "SMTP", "port": "25", "desc": "简单邮件传输协议"},
            {"name": "DNS", "port": "53", "desc": "域名系统"},
            {"name": "SSH", "port": "22", "desc": "安全外壳协议"},
            {"name": "Telnet", "port": "23", "desc": "远程终端协议"},
            {"name": "SNMP", "port": "161", "desc": "简单网络管理协议"},
            {"name": "DHCP", "port": "67/68", "desc": "动态主机配置协议"},
        ]
    },
    {
        "number": 3,
        "name": "传输层",
        "name_en": "Transport Layer",
        "pdu": "段 (Segment) / 数据报 (Datagram)",
        "icon": "📦",
        "color": "#2ecc71",
        "function": "提供端到端的通信服务。TCP提供可靠传输，UDP提供高效传输。",
        "key_concepts": [
            "TCP：面向连接、可靠、有序、流量控制、拥塞控制",
            "UDP：无连接、不可靠但快速、适合实时应用",
            "端口号标识不同应用进程",
            "TCP三次握手建立连接",
            "TCP四次挥手断开连接",
            "滑动窗口实现流量控制"
        ],
        "osi_mapping": "对应OSI第4层（传输层）",
        "protocols": [
            {"name": "TCP", "port": "可变", "desc": "传输控制协议，可靠传输"},
            {"name": "UDP", "port": "可变", "desc": "用户数据报协议，快速传输"},
        ]
    },
    {
        "number": 2,
        "name": "网际层",
        "name_en": "Internet Layer",
        "pdu": "包/数据包 (Packet)",
        "icon": "🗺️",
        "color": "#3498db",
        "function": "负责数据包的路由和转发。将数据包从源主机发送到目的主机，可能跨越多个网络。",
        "key_concepts": [
            "IP地址逻辑寻址",
            "路由选择决定数据包路径",
            "数据包分片和重组",
            "IPv4: 32位地址，约43亿个",
            "IPv6: 128位地址，几乎无限",
            "路由器工作在此层"
        ],
        "osi_mapping": "对应OSI第3层（网络层）",
        "protocols": [
            {"name": "IPv4", "port": "N/A", "desc": "互联网协议第4版"},
            {"name": "IPv6", "port": "N/A", "desc": "互联网协议第6版"},
            {"name": "ICMP", "port": "N/A", "desc": "互联网控制报文协议"},
            {"name": "ARP", "port": "N/A", "desc": "地址解析协议"},
            {"name": "RARP", "port": "N/A", "desc": "反向地址解析协议"},
            {"name": "IGMP", "port": "N/A", "desc": "互联网组管理协议"},
        ]
    },
    {
        "number": 1,
        "name": "网络接口层",
        "name_en": "Network Interface Layer",
        "pdu": "帧 (Frame) / 比特 (Bits)",
        "icon": "🔗",
        "color": "#9b59b6",
        "function": "对应OSI的数据链路层和物理层。负责实际的数据传输，包括物理介质访问和数据帧的封装。",
        "key_concepts": [
            "合并了OSI的数据链路层和物理层",
            "MAC地址物理寻址",
            "比特流在物理介质上传输",
            "以太网、Wi-Fi等局域网技术",
            "交换机和集线器工作在此层"
        ],
        "osi_mapping": "对应OSI第2/1层（数据链路层+物理层）",
        "protocols": [
            {"name": "Ethernet", "port": "N/A", "desc": "以太网协议"},
            {"name": "Wi-Fi (802.11)", "port": "N/A", "desc": "无线局域网协议"},
            {"name": "ARP", "port": "N/A", "desc": "地址解析协议"},
            {"name": "PPP", "port": "N/A", "desc": "点对点协议"},
        ]
    },
]
