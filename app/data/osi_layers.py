"""OSI 7-layer model raw data."""

OSI_LAYERS = [
    {
        "number": 7,
        "name": "应用层",
        "name_en": "Application Layer",
        "pdu": "数据 (Data)",
        "icon": "🌐",
        "color": "#e74c3c",
        "function": "为用户应用程序提供网络服务接口，是最接近用户的层。负责处理特定的应用程序细节，如文件传输、电子邮件、远程登录等。",
        "key_concepts": [
            "提供用户接口和网络服务",
            "协议数据单元为数据(Data)",
            "不包含用户应用程序本身，而是提供协议支持",
            "常见服务：HTTP, FTP, SMTP, DNS, Telnet, SSH"
        ],
        "protocols": [
            {"name": "HTTP/HTTPS", "port": "80/443", "desc": "超文本传输协议，Web浏览的基础。HTTPS增加TLS/SSL加密", "headers": ["请求行(Method/URL/Version)", "Host", "Content-Type", "Content-Length", "Cookie", "Authorization"]},
            {"name": "FTP", "port": "20/21", "desc": "文件传输协议，支持文件上传下载。21端口控制连接，20端口数据连接", "headers": ["USER", "PASS", "LIST", "RETR", "STOR", "QUIT"]},
            {"name": "SMTP", "port": "25/587", "desc": "简单邮件传输协议，用于发送电子邮件", "headers": ["MAIL FROM", "RCPT TO", "DATA", "QUIT"]},
            {"name": "DNS", "port": "53", "desc": "域名系统，将域名解析为IP地址，使用UDP/TCP", "headers": ["Transaction ID", "Flags", "Questions", "Answers", "Authority", "Additional"]},
            {"name": "SSH", "port": "22", "desc": "安全外壳协议，加密的远程登录和命令执行", "headers": ["Version", "Key Exchange", "Encryption", "MAC"]},
            {"name": "Telnet", "port": "23", "desc": "远程终端协议，明文传输（不安全）", "headers": ["IAC", "Command", "Option"]},
            {"name": "SNMP", "port": "161/162", "desc": "简单网络管理协议，网络设备监控和管理", "headers": ["Version", "Community", "PDU Type", "Request ID"]},
            {"name": "DHCP", "port": "67/68", "desc": "动态主机配置协议，自动分配IP地址", "headers": ["Op", "HType", "HLen", "XID", "CIAddr", "YIAddr"]},
            {"name": "现代网络架构 Modern Web Networking", "port": "N/A", "desc": "CDN、反向代理、负载均衡、Anycast、服务网格等现代访问链路", "headers": ["CDN", "Reverse Proxy", "Load Balancer", "Anycast", "Service Mesh"]},
            {"name": "网络工具 Network Tools", "port": "N/A", "desc": "ping、traceroute、dig、curl、tcpdump、Wireshark、ss 等排障工具体系", "headers": ["ping", "traceroute", "dig", "curl", "tcpdump"]},
        ]
    },
    {
        "number": 6,
        "name": "表示层",
        "name_en": "Presentation Layer",
        "pdu": "数据 (Data)",
        "icon": "🔄",
        "color": "#e67e22",
        "function": "负责数据格式转换、加密/解密、压缩/解压缩。确保发送方的数据能被接收方正确理解，是网络翻译官。",
        "key_concepts": [
            "数据格式转换（如ASCII ↔ EBCDIC）",
            "数据加密与解密（SSL/TLS在此层工作）",
            "数据压缩与解压缩",
            "图像格式处理（JPEG, GIF, PNG）",
            "字符编码转换（UTF-8, GBK等）"
        ],
        "protocols": [
            {"name": "SSL/TLS", "port": "N/A", "desc": "安全套接层/传输层安全，提供数据加密和身份验证", "headers": ["ContentType", "Version", "Length", "HandshakeType"]},
            {"name": "JPEG/PNG/GIF", "port": "N/A", "desc": "图像编码格式标准", "headers": ["Header", "Color Space", "Compression"]},
            {"name": "ASCII/UTF-8", "port": "N/A", "desc": "字符编码标准", "headers": ["BOM", "Code Point"]},
            {"name": "MIME", "port": "N/A", "desc": "多用途互联网邮件扩展，定义邮件附件和内容类型", "headers": ["Content-Type", "Content-Transfer-Encoding", "Content-Disposition"]},
        ]
    },
    {
        "number": 5,
        "name": "会话层",
        "name_en": "Session Layer",
        "pdu": "数据 (Data)",
        "icon": "🤝",
        "color": "#f1c40f",
        "function": "负责建立、管理和终止会话连接。提供对话控制（单工、半双工、全双工），实现数据同步和检查点恢复。",
        "key_concepts": [
            "建立、管理和终止会话",
            "对话控制：单工/半双工/全双工",
            "数据同步和检查点恢复",
            "会话认证和授权",
            "RPC（远程过程调用）在此层工作"
        ],
        "protocols": [
            {"name": "NetBIOS", "port": "137-139", "desc": "网络基本输入输出系统，局域网通信", "headers": ["Name", "Type", "Flags", "TTL"]},
            {"name": "RPC", "port": "111", "desc": "远程过程调用，允许程序调用远程服务器上的过程", "headers": ["Program Number", "Version", "Procedure", "Credentials"]},
            {"name": "PPTP", "port": "1723", "desc": "点对点隧道协议，VPN技术", "headers": ["MessageType", "Cookie", "CallID"]},
            {"name": "L2TP", "port": "1701", "desc": "第二层隧道协议，VPN隧道", "headers": ["TunnelID", "SessionID", "Ns", "Nr"]},
            {"name": "SCP", "port": "22", "desc": "安全复制协议，基于SSH的文件传输", "headers": ["Mode", "Length", "Filename"]},
        ]
    },
    {
        "number": 4,
        "name": "传输层",
        "name_en": "Transport Layer",
        "pdu": "段/报文段 (Segment)",
        "icon": "📦",
        "color": "#2ecc71",
        "function": "提供端到端的可靠数据传输。负责分段、重组、流量控制、差错控制。是OSI模型中最关键的一层。",
        "key_concepts": [
            "端到端（进程到进程）的逻辑通信",
            "分段与重组：将大数据块分成段",
            "端口号寻址：标识应用程序",
            "连接管理：TCP三次握手/四次挥手",
            "流量控制：滑动窗口机制",
            "差错控制：校验和、确认、重传"
        ],
        "protocols": [
            {"name": "TCP", "port": "可变", "desc": "传输控制协议，面向连接、可靠传输。提供流量控制、拥塞控制、有序传输", "headers": ["源端口(16bit)", "目的端口(16bit)", "序列号(32bit)", "确认号(32bit)", "数据偏移(4bit)", "标志位(6bit:URG/ACK/PSH/RST/SYN/FIN)", "窗口大小(16bit)", "校验和(16bit)", "紧急指针(16bit)"]},
            {"name": "UDP", "port": "可变", "desc": "用户数据报协议，无连接、不可靠但快速。适合实时应用", "headers": ["源端口(16bit)", "目的端口(16bit)", "长度(16bit)", "校验和(16bit)"]},
            {"name": "SCTP", "port": "可变", "desc": "流控制传输协议，支持多流、多宿主", "headers": ["源端口", "目的端口", "验证标签", "校验和"]},
            {"name": "TLS/SSL", "port": "N/A", "desc": "在传输层之上的安全协议，提供加密通信", "headers": ["ContentType", "Version", "Length", "Fragment"]},
        ]
    },
    {
        "number": 3,
        "name": "网络层",
        "name_en": "Network Layer",
        "pdu": "包/数据包 (Packet)",
        "icon": "🗺️",
        "color": "#3498db",
        "function": "负责逻辑寻址和路由选择。将数据包从源主机通过网络路径传输到目的主机，实现跨网络通信。",
        "key_concepts": [
            "逻辑寻址（IP地址）",
            "路由选择：决定数据包的最优路径",
            "分组转发：将数据包从输入端口转到输出端口",
            "拥塞控制与 QoS：避免网络路径过载",
            "NAT网络地址转换",
            "分片与重组"
        ],
        "protocols": [
            {"name": "IPv4", "port": "N/A", "desc": "互联网协议第4版，32位地址，提供无连接的数据报服务", "headers": ["版本(4bit)", "首部长度(4bit)", "服务类型(8bit)", "总长度(16bit)", "标识(16bit)", "标志(3bit)", "片偏移(13bit)", "TTL(8bit)", "协议(8bit)", "首部校验和(16bit)", "源IP(32bit)", "目的IP(32bit)"]},
            {"name": "流量整形与拥塞控制 Traffic Shaping/Congestion Control", "port": "N/A", "desc": "用整形、限速、排队、ECN 和 TCP 拥塞窗口控制网络负载", "headers": ["分类/标记", "队列", "令牌桶", "拥塞窗口 cwnd", "ECN"]},
            {"name": "IPv6", "port": "N/A", "desc": "互联网协议第6版，128位地址，解决IPv4地址耗尽问题", "headers": ["版本(4bit)", "流标签(20bit)", "负载长度(16bit)", "下一个首部(8bit)", "跳数限制(8bit)", "源地址(128bit)", "目的地址(128bit)"]},
            {"name": "ICMP", "port": "N/A", "desc": "互联网控制报文协议，用于错误报告和诊断（ping, traceroute）", "headers": ["类型(8bit)", "代码(8bit)", "校验和(16bit)", "标识符(16bit)", "序列号(16bit)"]},
            {"name": "ARP", "port": "N/A", "desc": "地址解析协议，将IP地址解析为MAC地址", "headers": ["硬件类型", "协议类型", "硬件地址长度", "协议地址长度", "操作码", "发送方MAC", "发送方IP", "目标MAC", "目标IP"]},
            {"name": "路由算法 Routing Algorithms", "port": "N/A", "desc": "最长前缀匹配、距离向量、链路状态、路径向量、ECMP 等路由决策方法", "headers": ["Metric", "Next Hop", "Prefix", "Administrative Distance", "AS_PATH"]},
            {"name": "OSPF", "port": "N/A", "desc": "开放最短路径优先，链路状态路由协议", "headers": ["版本", "类型", "包长度", "路由器ID", "区域ID", "校验和"]},
            {"name": "BGP", "port": "179", "desc": "边界网关协议，自治系统间路由协议", "headers": ["标记(16字节)", "长度(2字节)", "类型(1字节)"]},
            {"name": "NAT", "port": "N/A", "desc": "网络地址转换，将私有IP转换为公有IP", "headers": ["内部本地地址", "内部全局地址", "外部本地地址", "外部全局地址"]},
            {"name": "网络性能 Performance Troubleshooting", "port": "N/A", "desc": "RTT、带宽、BDP、吞吐量、抖动、丢包、bufferbloat 与性能定位", "headers": ["RTT", "BDP", "Jitter", "Loss", "Throughput"]},
            {"name": "网络安全体系 Network Security", "port": "N/A", "desc": "ACL、防火墙状态表、VPN、TLS、DNSSEC、零信任与常见攻击面", "headers": ["ACL", "Stateful Firewall", "VPN", "TLS", "DNSSEC"]},
        ]
    },
    {
        "number": 2,
        "name": "数据链路层",
        "name_en": "Data Link Layer",
        "pdu": "帧 (Frame)",
        "icon": "🔗",
        "color": "#9b59b6",
        "function": "负责节点到节点的可靠传输。将数据包封装成帧，提供物理寻址（MAC地址），差错检测，流量控制。分为LLC和MAC两个子层。",
        "key_concepts": [
            "物理寻址（MAC地址，48位）",
            "帧封装：添加帧头和帧尾",
            "差错检测：CRC校验",
            "流量控制：停等协议、滑动窗口",
            "LLC子层（逻辑链路控制）：提供SAP服务访问点",
            "MAC子层（媒体访问控制）：控制介质访问",
            "交换机工作在此层"
        ],
        "protocols": [
            {"name": "Ethernet", "port": "N/A", "desc": "以太网，最常用的局域网技术。IEEE 802.3标准", "headers": ["目的MAC(6字节)", "源MAC(6字节)", "类型/长度(2字节)", "数据(46-1500字节)", "FCS/CRC(4字节)"]},
            {"name": "差错校验 Checksum/Hamming/CRC", "port": "N/A", "desc": "校验和、海明码、CRC 等差错检测与纠错机制总览", "headers": ["校验和", "奇偶校验", "海明码", "CRC/FCS"]},
            {"name": "IEEE 802.x", "port": "N/A", "desc": "IEEE 局域网/城域网标准族总览，覆盖 802.3、802.11、802.1Q、802.1X 等", "headers": ["802.3 Ethernet", "802.11 Wi-Fi", "802.1Q VLAN", "802.1X Access Control"]},
            {"name": "Wi-Fi", "port": "N/A", "desc": "无线局域网，IEEE 802.11标准", "headers": ["帧控制(2字节)", "持续时间(2字节)", "地址1-4(各6字节)", "序列控制(2字节)", "帧体", "FCS(4字节)"]},
            {"name": "无线网络 Wi-Fi Advanced", "port": "N/A", "desc": "802.11 关联认证、CSMA/CA、信道、漫游、WPA2/WPA3 与无线排障", "headers": ["SSID", "BSSID", "CSMA/CA", "Channel", "WPA3"]},
            {"name": "PPP", "port": "N/A", "desc": "点对点协议，用于直接连接两台计算机", "headers": ["标志(1字节)", "地址(1字节)", "控制(1字节)", "协议(2字节)", "数据", "FCS(2字节)"]},
            {"name": "VLAN", "port": "N/A", "desc": "虚拟局域网，IEEE 802.1Q，在以太网帧中插入VLAN标签", "headers": ["TPID(0x8100)", "优先级(3bit)", "CFI(1bit)", "VLAN ID(12bit)"]},
            {"name": "802.1X", "port": "N/A", "desc": "基于端口的网络访问控制，常用于企业有线和无线准入认证", "headers": ["EAPOL Version", "Packet Type", "Body Length", "EAP Payload"]},
            {"name": "802.1p", "port": "N/A", "desc": "二层优先级标记，使用 802.1Q 标签中的 PCP 字段实现 CoS/QoS", "headers": ["PCP(3bit)", "DEI(1bit)", "VLAN ID(12bit)"]},
            {"name": "STP", "port": "N/A", "desc": "生成树协议，防止交换机环路", "headers": ["协议ID", "版本", "消息类型", "标志", "根ID", "路径成本", "桥ID", "端口ID"]},
            {"name": "RSTP", "port": "N/A", "desc": "快速生成树协议，IEEE 802.1w，比传统 STP 收敛更快", "headers": ["Protocol Version", "BPDU Type", "Flags", "Root ID", "Bridge ID"]},
            {"name": "MSTP", "port": "N/A", "desc": "多生成树协议，IEEE 802.1s，把多个 VLAN 映射到不同生成树实例", "headers": ["MST Config ID", "CIST", "MSTI", "BPDU"]},
            {"name": "HDLC", "port": "N/A", "desc": "高级数据链路控制，面向比特的同步协议", "headers": ["标志(0x7E)", "地址(1字节)", "控制(1字节)", "数据", "FCS(2字节)"]},
            {"name": "MAC", "port": "N/A", "desc": "媒体访问控制协议：CSMA/CD(以太网), CSMA/CA(无线)", "headers": ["退避算法", "碰撞检测", "信道侦听"]},
        ]
    },
    {
        "number": 1,
        "name": "物理层",
        "name_en": "Physical Layer",
        "pdu": "比特流 (Bits)",
        "icon": "⚡",
        "color": "#1abc9c",
        "function": "负责在物理介质上传输原始比特流。定义电气、机械、时序接口规范。是所有网络通信的基础。",
        "key_concepts": [
            "比特流传输：0和1的电信号/光信号/无线信号",
            "电气规范：电压水平、数据速率、最大传输距离",
            "机械规范：连接器形状、引脚数量",
            "功能规范：每个引脚的功能",
            "时序规范：信号持续时间、传输速率",
            "编码方式：NRZ、曼彻斯特编码、4B/5B",
            "中继器、集线器(Hub)工作在此层"
        ],
        "protocols": [
            {"name": "RS-232", "port": "N/A", "desc": "串行通信标准，定义电气特性和连接器", "headers": ["TXD", "RXD", "RTS", "CTS", "DTR", "DSR"]},
            {"name": "Ethernet物理层", "port": "N/A", "desc": "10BASE-T, 100BASE-TX, 1000BASE-T等", "headers": ["信号编码", "传输速率", "最大距离"]},
            {"name": "10BASE 系列", "port": "N/A", "desc": "早期 10Mbps 以太网物理层标准族，包含 10BASE5、10BASE2、10BASE-T、10BASE-FL", "headers": ["10Mbps", "BASE 基带", "同轴/双绞线/光纤", "共享介质/星型链路"]},
            {"name": "10BASE-T", "port": "N/A", "desc": "10Mbps 双绞线以太网，RJ-45，最大链路 100m", "headers": ["双绞线", "曼彻斯特编码", "100m", "星型拓扑"]},
            {"name": "10BASE2", "port": "N/A", "desc": "10Mbps 细同轴总线以太网，最大单段约 185m", "headers": ["细同轴", "BNC/T型头", "终端电阻", "总线拓扑"]},
            {"name": "10BASE5", "port": "N/A", "desc": "10Mbps 粗同轴早期以太网，最大单段约 500m", "headers": ["粗同轴", "AUI/收发器", "500m", "共享总线"]},
            {"name": "10BASE-FL", "port": "N/A", "desc": "10Mbps 光纤以太网，适合较远距离和抗电磁干扰场景", "headers": ["光纤", "10Mbps", "约2km", "点到点"]},
            {"name": "DSL", "port": "N/A", "desc": "数字用户线路，利用电话线传输数据", "headers": ["频段划分", "调制方式", "速率"]},
            {"name": "SONET/SDH", "port": "N/A", "desc": "同步光纤网络，高速光纤传输标准", "headers": ["帧结构", "传输速率等级", "同步方式"]},
            {"name": "USB", "port": "N/A", "desc": "通用串行总线，设备连接标准", "headers": ["信号线", "供电", "传输速率"]},
            {"name": "Bluetooth", "port": "N/A", "desc": "蓝牙，短距离无线通信", "headers": ["频段2.4GHz", "跳频", "功率等级"]},
        ]
    },
]
