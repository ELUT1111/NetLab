"""Additional protocol detail pages used to complete related links."""

EXTRA_PROTOCOL_DETAILS = {
    "SFTP": {
        "name": "SFTP",
        "summary": "基于 SSH 的安全文件传输协议",
        "what": """SFTP（SSH File Transfer Protocol）是在 SSH 安全通道上运行的文件传输协议。它和传统 FTP/FTPS 不是同一个协议族。

SFTP 通过 SSH 提供身份认证、加密和完整性保护，常用于服务器文件上传、自动化部署、备份同步等场景。""",
        "how": """**SFTP 工作过程：**

1. 客户端连接服务器 TCP 22 端口
2. SSH 握手，协商加密算法并验证服务器身份
3. 用户通过密码、公钥或其他方式认证
4. 在 SSH 连接内打开 SFTP 子系统
5. 使用 SFTP 命令进行目录列表、上传、下载、重命名和删除

SFTP 只需要一个 SSH 连接，不像 FTP 那样区分控制连接和数据连接。""",
        "header_fields": [
            {"field": "Length", "size": "4字节", "desc": "SFTP 数据包长度"},
            {"field": "Type", "size": "1字节", "desc": "消息类型，如 INIT、OPEN、READ、WRITE"},
            {"field": "Request ID", "size": "4字节", "desc": "请求编号，用于匹配响应"},
            {"field": "Payload", "size": "可变", "desc": "路径、文件句柄、偏移量、数据等"},
        ],
        "example": """**常用命令：**
```
sftp user@example.com
sftp> ls
sftp> put app.tar.gz
sftp> get remote.log
```

**与 FTP 的区别：**
```
FTP:  明文或另加 TLS，多连接，常见端口 21/20
SFTP: 基于 SSH，单连接，默认端口 22
```""",
        "use_cases": ["安全上传下载文件", "服务器运维", "自动化部署", "备份同步"],
        "related": ["SSH", "FTP", "SCP"],
        "tips": [
            "SFTP 不是 FTP over SSH，而是 SSH 的文件传输子系统",
            "SFTP 默认使用 TCP 22",
            "公钥认证比密码认证更适合自动化任务",
        ],
    },
    "POP3": {
        "name": "POP3",
        "summary": "邮局协议，常用于下载邮件",
        "what": """POP3（Post Office Protocol version 3）是邮件接收协议，设计目标是把服务器上的邮件下载到客户端。

它模型简单，适合单设备收取邮件；多设备同步、服务器端文件夹和状态管理通常更适合 IMAP。""",
        "how": """**POP3 会话阶段：**

1. Authorization：用户认证
2. Transaction：列出、下载、标记删除邮件
3. Update：会话结束后执行删除等变更

POP3 常见端口是 110；使用 TLS 的 POP3S 常见端口是 995。""",
        "header_fields": [
            {"field": "USER", "size": "可变", "desc": "用户名"},
            {"field": "PASS", "size": "可变", "desc": "密码"},
            {"field": "LIST", "size": "命令", "desc": "列出邮件编号和大小"},
            {"field": "RETR", "size": "命令", "desc": "下载指定邮件"},
            {"field": "DELE", "size": "命令", "desc": "标记删除指定邮件"},
        ],
        "example": """**POP3 命令示例：**
```
USER alice
PASS secret
LIST
RETR 1
QUIT
```""",
        "use_cases": ["传统邮件客户端下载", "简单邮箱收取", "低复杂度邮件接收"],
        "related": ["SMTP", "IMAP", "SSL/TLS"],
        "tips": [
            "POP3 主要负责收邮件，SMTP 负责发邮件",
            "POP3S 使用 TLS 加密，常见端口 995",
            "多设备同步优先考虑 IMAP",
        ],
    },
    "IMAP": {
        "name": "IMAP",
        "summary": "互联网消息访问协议，适合多设备邮件同步",
        "what": """IMAP（Internet Message Access Protocol）是邮件接收和同步协议。它把邮件保留在服务器上，客户端同步文件夹、已读状态、搜索结果等。

相比 POP3，IMAP 更适合手机、电脑、网页邮箱等多终端同时访问同一个邮箱。""",
        "how": """**IMAP 工作方式：**

1. 客户端连接服务器并认证
2. 选择邮箱文件夹，如 INBOX
3. 同步邮件头、正文、附件和状态
4. 客户端操作会反映到服务器，如已读、移动、删除

IMAP 常见端口是 143；IMAPS 常见端口是 993。""",
        "header_fields": [
            {"field": "LOGIN", "size": "命令", "desc": "用户认证"},
            {"field": "SELECT", "size": "命令", "desc": "选择邮箱文件夹"},
            {"field": "FETCH", "size": "命令", "desc": "获取邮件内容或元数据"},
            {"field": "STORE", "size": "命令", "desc": "修改邮件状态，如已读"},
            {"field": "UID", "size": "命令", "desc": "使用稳定邮件编号操作"},
        ],
        "example": """**IMAP 命令示例：**
```
A001 LOGIN alice secret
A002 SELECT INBOX
A003 FETCH 1 BODY[HEADER]
A004 LOGOUT
```""",
        "use_cases": ["多设备邮件同步", "网页邮箱", "服务器端邮件搜索", "保留邮件状态"],
        "related": ["SMTP", "POP3", "SSL/TLS"],
        "tips": [
            "IMAP 适合同步，POP3 适合简单下载",
            "IMAPS 默认端口 993",
            "邮件状态通常保存在服务器端",
        ],
    },
    "GRE": {
        "name": "GRE",
        "summary": "通用路由封装协议，用于隧道承载三层流量",
        "what": """GRE（Generic Routing Encapsulation）是一种隧道封装协议，可以把一种网络层协议封装在另一种网络层协议中。

GRE 本身不提供加密，常与 IPSec 组合使用，以获得隧道封装和安全保护。""",
        "how": """**GRE 隧道过程：**

1. 原始 IP 包进入隧道接口
2. 添加 GRE 头部
3. 添加外层 IP 头，目的地址是隧道对端
4. 中间网络按外层 IP 转发
5. 对端去掉外层 IP 和 GRE 头，恢复原始包

GRE 常用于站点互联、承载动态路由协议、跨网络传递非 IP 或组播流量。""",
        "header_fields": [
            {"field": "Flags", "size": "若干 bit", "desc": "校验、Key、序列号等标志"},
            {"field": "Protocol Type", "size": "2字节", "desc": "被封装协议类型，如 IPv4"},
            {"field": "Key", "size": "可选", "desc": "隧道标识"},
            {"field": "Sequence Number", "size": "可选", "desc": "可选序列号"},
        ],
        "example": """**封装结构：**
```
外层 IP 头 | GRE 头 | 原始 IP 包
```""",
        "use_cases": ["站点到站点隧道", "承载 OSPF 等动态路由", "和 IPSec 组合加密"],
        "related": ["IPSec", "PPTP", "IPv4"],
        "tips": [
            "GRE 不加密，安全需求通常配合 IPSec",
            "GRE 会增加额外头部，可能影响 MTU",
            "GRE 协议号是 47，不是 TCP/UDP 端口 47",
        ],
    },
    "IPSec": {
        "name": "IPSec",
        "summary": "网络层安全协议族，常用于 VPN",
        "what": """IPSec 是一组在网络层提供认证、完整性和加密能力的协议，常用于站点到站点 VPN 和远程接入 VPN。

IPSec 可以保护 IP 包本身，对上层 TCP、UDP、HTTP 等应用相对透明。""",
        "how": """**核心组件：**

1. IKE/IKEv2：协商安全参数和密钥
2. AH：提供认证和完整性，较少单独使用
3. ESP：提供加密、认证和完整性，是主流选择
4. 传输模式：保护原 IP 载荷
5. 隧道模式：封装整个原 IP 包，常用于 VPN

NAT 场景中常使用 NAT-T，把 IPSec ESP 封装进 UDP 4500。""",
        "header_fields": [
            {"field": "SPI", "size": "4字节", "desc": "安全参数索引，标识安全关联"},
            {"field": "Sequence Number", "size": "4字节", "desc": "防重放序列号"},
            {"field": "Payload Data", "size": "可变", "desc": "被保护的数据"},
            {"field": "Authentication Data", "size": "可变", "desc": "完整性校验数据"},
        ],
        "example": """**隧道模式结构：**
```
新 IP 头 | ESP 头 | 原始 IP 包 | ESP Trailer | ESP Auth
```""",
        "use_cases": ["企业 VPN", "站点互联", "云上 VPC 隧道", "保护三层通信"],
        "related": ["GRE", "L2TP", "NAT"],
        "tips": [
            "IPSec 工作在网络层，TLS 工作在应用数据之上",
            "ESP 协议号是 50",
            "NAT-T 常用 UDP 4500",
        ],
    },
    "BOOTP": {
        "name": "BOOTP",
        "summary": "早期主机启动配置协议，DHCP 的前身",
        "what": """BOOTP（Bootstrap Protocol）用于无盘工作站等设备在启动时获取 IP 地址、网关和启动服务器信息。

它改进了 RARP 的局限，支持跨路由器中继，但配置通常是静态映射。DHCP 后来在 BOOTP 基础上发展出动态租约和丰富选项。""",
        "how": """**BOOTP 流程：**

1. 客户端启动时广播 BOOTP Request
2. BOOTP 服务器根据客户端硬件地址查找配置
3. 服务器返回 IP、网关、启动文件名等信息
4. 客户端可继续通过 TFTP 下载启动文件

BOOTP 使用 UDP 67/68，和 DHCP 端口相同。""",
        "header_fields": [
            {"field": "op", "size": "1字节", "desc": "请求或响应"},
            {"field": "xid", "size": "4字节", "desc": "事务 ID"},
            {"field": "ciaddr", "size": "4字节", "desc": "客户端 IP"},
            {"field": "yiaddr", "size": "4字节", "desc": "分配给客户端的 IP"},
            {"field": "chaddr", "size": "16字节", "desc": "客户端硬件地址"},
        ],
        "example": """**协议演进：**
```
RARP -> BOOTP -> DHCP
```""",
        "use_cases": ["早期无盘工作站启动", "网络启动历史协议", "理解 DHCP 演进"],
        "related": ["RARP", "DHCP"],
        "tips": [
            "BOOTP 已基本被 DHCP 取代",
            "DHCP 保留了与 BOOTP 的兼容关系",
            "BOOTP 通常依赖静态配置，不像 DHCP 有动态租约池",
        ],
    },
    "Thunderbolt": {
        "name": "Thunderbolt",
        "summary": "高速外设互连技术，可承载 PCIe、DisplayPort 和网络连接",
        "what": """Thunderbolt 是高速外设连接技术，常见于笔记本、扩展坞、显示器和高速存储设备。

从网络学习角度看，它不是典型互联网协议，而是物理/链路互连技术；某些系统支持 Thunderbolt Bridge，把两台主机通过 Thunderbolt 建成高速点对点网络。""",
        "how": """**工作特点：**

1. 通过线缆建立高速点对点链路
2. 可承载 PCIe、DisplayPort、USB 等多种协议
3. 支持菊花链和扩展坞
4. 在支持的系统中可创建网络接口进行 IP 通信

它更接近网络接口层和物理连接能力，而不是 TCP/IP 栈中的应用协议。""",
        "header_fields": [
            {"field": "Lane", "size": "实现相关", "desc": "高速信号通道"},
            {"field": "Tunneling", "size": "实现相关", "desc": "承载 PCIe、DisplayPort 等协议"},
            {"field": "Security Level", "size": "实现相关", "desc": "设备授权和安全策略"},
        ],
        "example": """**典型场景：**
```
主机 -> Thunderbolt 扩展坞 -> 网卡/显示器/存储
主机 A -> Thunderbolt Bridge -> 主机 B
```""",
        "use_cases": ["扩展坞", "高速存储", "外接显示器", "点对点高速连接"],
        "related": ["USB", "Ethernet PHY"],
        "tips": [
            "Thunderbolt 是高速互连技术，不是 IP 路由协议",
            "用于网络时通常表现为系统中的一个网络接口",
            "线缆、版本和设备能力会影响可用带宽",
        ],
    },
    "IEEE 802.x": {
        "name": "IEEE 802.x",
        "summary": "IEEE 局域网和城域网标准族总览",
        "what": """IEEE 802.x 是一组局域网（LAN）和城域网（MAN）标准，主要覆盖 OSI 物理层和数据链路层。学习 802.x 时，重点不是把它当成单一协议，而是理解它是一整个标准族。

常见成员包括：802.3 以太网、802.11 Wi-Fi、802.1Q VLAN、802.1D STP、802.1w RSTP、802.1s MSTP、802.1X 端口访问控制、802.1p 优先级标记、802.15 WPAN。""",
        "how": """**802.x 标准族的学习方式：**

1. 先按介质区分：有线以太网看 802.3，无线局域网看 802.11，个人区域网看 802.15
2. 再按交换网络能力区分：VLAN 看 802.1Q，生成树看 802.1D/802.1w/802.1s
3. 按接入控制区分：企业准入认证看 802.1X
4. 按服务质量区分：二层优先级看 802.1p

802.x 大多工作在链路层附近，和 IP、TCP、HTTP 的关系是：802.x 负责把本地链路打通并正确封装帧，上层协议在这个基础上继续寻址、传输和应用交互。""",
        "header_fields": [
            {"field": "802.3", "size": "标准族", "desc": "以太网，有线局域网物理层和 MAC 层"},
            {"field": "802.11", "size": "标准族", "desc": "无线局域网，也就是 Wi-Fi 的基础"},
            {"field": "802.1Q", "size": "4字节标签", "desc": "VLAN 标签，在以太网帧中标识 VLAN ID 和 PCP 优先级"},
            {"field": "802.1X", "size": "认证框架", "desc": "基于端口的网络访问控制，常与 EAP/RADIUS 配合"},
            {"field": "802.1D/1w/1s", "size": "生成树系列", "desc": "STP、RSTP、MSTP，用于防环和冗余收敛"},
            {"field": "802.15", "size": "标准族", "desc": "无线个人区域网络，如低功耗 WPAN"},
        ],
        "example": """**典型园区网中的 802.x：**
```
PC --802.3--> Access Switch --802.1Q Trunk--> Core Switch
 |                  |
802.1X           802.1D/1w/1s
准入认证          防环与冗余

Phone/Laptop --802.11 Wi-Fi--> AP --802.3/802.1Q--> Switch
```

**常见对应关系：**
```
802.3   = Ethernet
802.11  = Wi-Fi
802.1Q  = VLAN Tagging
802.1X  = Port-Based Network Access Control
802.1p  = Layer 2 Priority / CoS
802.1D  = STP
802.1w  = RSTP
802.1s  = MSTP
802.15  = WPAN
```""",
        "use_cases": ["园区网设计", "交换网络学习", "无线网络学习", "企业准入控制", "二层 QoS", "物联网链路层基础"],
        "related": ["Ethernet", "Wi-Fi", "VLAN", "STP", "802.1X", "802.1p", "RSTP", "MSTP", "IEEE 802.15"],
        "tips": [
            "802.x 不是一个协议，而是一组链路层和物理层标准",
            "802.1 系列多与桥接、VLAN、认证、生成树和 QoS 有关",
            "802.3 和 802.11 分别对应最常见的有线和无线局域网",
            "排障时先确认 802.x 链路层是否正常，再看 IP/TCP/应用层",
        ],
    },
    "802.1X": {
        "name": "802.1X",
        "summary": "基于端口的网络访问控制标准",
        "what": """IEEE 802.1X 是基于端口的网络访问控制标准，常用于企业有线接入、无线 WPA/WPA2/WPA3-Enterprise 认证。

它的核心目标是：设备刚接入交换机端口或无线 AP 时，先不允许正常访问网络，必须完成身份认证后才放行。""",
        "how": """**802.1X 三个角色：**

1. Supplicant：请求接入的客户端，如 PC、手机、打印机
2. Authenticator：接入控制设备，如交换机或无线 AP
3. Authentication Server：认证服务器，常见是 RADIUS

**基本流程：**
1. 客户端接入端口，端口处于未授权状态
2. 交换机/AP 与客户端交换 EAPOL 报文
3. 交换机/AP 把认证信息转发给 RADIUS
4. RADIUS 判断用户、证书或设备是否合法
5. 认证成功后端口授权，可下发 VLAN、ACL、QoS 等策略""",
        "header_fields": [
            {"field": "EAPOL Version", "size": "1字节", "desc": "EAP over LAN 版本"},
            {"field": "Packet Type", "size": "1字节", "desc": "EAP-Packet、Start、Logoff、Key 等类型"},
            {"field": "Packet Body Length", "size": "2字节", "desc": "后续 EAPOL 载荷长度"},
            {"field": "EAP Payload", "size": "可变", "desc": "EAP 身份、挑战、证书或密钥相关数据"},
        ],
        "example": """**802.1X 接入链路：**
```
Client(Supplicant)
   | EAPOL
Switch/AP(Authenticator)
   | RADIUS
Authentication Server
```

**常见排障点：**
```
客户端未启用 802.1X
证书不受信任或过期
RADIUS shared secret 不一致
交换机端口未配置 dot1x
认证成功但动态 VLAN 下发错误
```""",
        "use_cases": ["企业有线准入", "WPA/WPA2/WPA3-Enterprise", "访客网络隔离", "动态 VLAN 下发", "零信任接入基础"],
        "related": ["IEEE 802.x", "Wi-Fi", "RADIUS", "VLAN"],
        "tips": [
            "802.1X 控制的是接入端口授权，不是加密协议本身",
            "无线企业认证中常见 802.1X + EAP + RADIUS",
            "认证成功后可以动态下发 VLAN 或 ACL",
            "802.1X 失败时要同时查客户端、交换机/AP、RADIUS 三侧日志",
        ],
    },
    "802.1p": {
        "name": "802.1p",
        "summary": "二层优先级标记，用于以太网 QoS",
        "what": """IEEE 802.1p 定义了以太网二层优先级标记，实际字段位于 802.1Q VLAN 标签中的 PCP（Priority Code Point）。

PCP 长度为 3 bit，可表示 0-7 共 8 个优先级，常用于语音、视频、控制流量和普通数据的差异化排队。""",
        "how": """**802.1p 工作方式：**

1. 终端、交换机或上游设备给以太网帧设置 PCP 值
2. 交换机读取 802.1Q 标签中的 PCP 字段
3. 根据本地 QoS 策略映射到不同队列
4. 拥塞时优先转发高优先级队列

802.1p 是二层 CoS 标记，IP 层常见的是 DSCP。实际网络中经常需要做 CoS 与 DSCP 的映射。""",
        "header_fields": [
            {"field": "PCP", "size": "3bit", "desc": "Priority Code Point，802.1p 优先级 0-7"},
            {"field": "DEI", "size": "1bit", "desc": "Drop Eligible Indicator，拥塞时是否更容易被丢弃"},
            {"field": "VLAN ID", "size": "12bit", "desc": "VLAN 编号，和 PCP 同在 802.1Q TCI 字段中"},
        ],
        "example": """**常见 PCP 使用习惯：**
```
0 = Best Effort 普通数据
1 = Background 后台流量
3 = Excellent Effort
4 = Controlled Load
5 = Video
6 = Voice
7 = Network Control
```

**802.1Q TCI：**
```
PCP(3bit) | DEI(1bit) | VLAN ID(12bit)
```""",
        "use_cases": ["语音 VLAN QoS", "视频会议优先级", "工业控制流量", "交换机队列调度", "CoS 到 DSCP 映射"],
        "related": ["VLAN", "IEEE 802.x", "Ethernet"],
        "tips": [
            "802.1p 字段实际在 802.1Q 标签里",
            "PCP 是二层优先级，DSCP 是三层优先级",
            "没有端到端 QoS 策略时，只打标不一定生效",
        ],
    },
    "RSTP": {
        "name": "RSTP",
        "summary": "快速生成树协议，IEEE 802.1w",
        "what": """RSTP（Rapid Spanning Tree Protocol）是 STP 的快速收敛版本，对应 IEEE 802.1w，后来被并入 IEEE 802.1D。

它保留 STP 防环思想，但改进端口角色、状态和握手机制，使交换网络在链路变化后能更快恢复转发。""",
        "how": """**RSTP 相比 STP 的关键变化：**

1. 端口状态简化为 Discarding、Learning、Forwarding
2. 增加 Alternate Port 和 Backup Port，提前准备备用路径
3. 使用 Proposal/Agreement 机制快速确认无环路径
4. 边缘端口可直接进入转发，适合连接终端

RSTP 与 STP 可以兼容，但一旦和传统 STP 设备互通，局部收敛速度可能退化。""",
        "header_fields": [
            {"field": "Protocol Version", "size": "1字节", "desc": "RSTP 使用版本 2"},
            {"field": "BPDU Type", "size": "1字节", "desc": "RSTP 使用 BPDU 携带端口角色和状态信息"},
            {"field": "Flags", "size": "1字节", "desc": "包含 Proposal、Agreement、Learning、Forwarding、Role 等位"},
            {"field": "Root ID / Bridge ID", "size": "各8字节", "desc": "根桥与发送桥标识"},
        ],
        "example": """**RSTP 端口角色：**
```
Root Port       到根桥的最佳端口
Designated Port 某网段到根桥的最佳出口
Alternate Port  根端口的备用路径
Backup Port     同一交换机到同一网段的备用端口
Edge Port       连接终端，直接转发
```""",
        "use_cases": ["园区网二层冗余", "替代传统 STP", "更快链路故障恢复", "接入交换机防环"],
        "related": ["STP", "MSTP", "IEEE 802.x", "Ethernet"],
        "tips": [
            "RSTP 是 802.1w，收敛速度通常明显快于传统 STP",
            "边缘端口应只连接终端，不应连接交换机",
            "RSTP 防环仍依赖正确的根桥规划和端口角色",
        ],
    },
    "MSTP": {
        "name": "MSTP",
        "summary": "多生成树协议，IEEE 802.1s",
        "what": """MSTP（Multiple Spanning Tree Protocol）对应 IEEE 802.1s，后来并入 IEEE 802.1Q。

它允许把多个 VLAN 映射到不同的生成树实例。相比每 VLAN 一棵树，MSTP 能减少实例数量；相比所有 VLAN 共用一棵树，又能实现一定程度的负载分担。""",
        "how": """**MSTP 工作方式：**

1. 管理员定义 MST Region，包括区域名、修订号和 VLAN 到实例的映射
2. 同一区域内交换机必须有一致配置，才能认为属于同一 MST Region
3. 每个 MST Instance 独立计算生成树
4. 不同 VLAN 可以映射到不同实例，从而走不同上行链路

MSTP 本质是在大规模 VLAN 网络中折中：减少生成树实例数量，同时保留冗余链路利用能力。""",
        "header_fields": [
            {"field": "MST Configuration ID", "size": "可变", "desc": "区域名、修订号、VLAN 映射摘要"},
            {"field": "CIST", "size": "实例", "desc": "公共和内部生成树，负责区域间拓扑"},
            {"field": "MSTI", "size": "实例", "desc": "MST 实例，区域内部按 VLAN 映射计算"},
            {"field": "BPDU", "size": "可变", "desc": "携带 CIST 和多个 MSTI 信息"},
        ],
        "example": """**VLAN 到实例映射：**
```
MST Instance 1: VLAN 10,20
MST Instance 2: VLAN 30,40

实例 1 以 SW-A 为根桥
实例 2 以 SW-B 为根桥
=> 不同业务 VLAN 可走不同上联，实现负载分担
```""",
        "use_cases": ["大量 VLAN 的园区网", "二层冗余负载分担", "减少 PVST 实例数量", "多交换机环路控制"],
        "related": ["STP", "RSTP", "VLAN", "IEEE 802.x"],
        "tips": [
            "MSTP 是 802.1s，后来并入 802.1Q",
            "区域名、修订号、VLAN 映射必须一致，才属于同一 MST Region",
            "MSTP 适合 VLAN 很多且仍需二层冗余的网络",
        ],
    },
    "10BASE 系列": {
        "name": "10BASE 系列",
        "summary": "早期 10Mbps 以太网物理层标准族",
        "what": """10BASE 系列是 IEEE 802.3 早期 10Mbps 以太网物理层标准族。名字里的 10 表示 10Mbps，BASE 表示基带传输，后缀表示介质或距离特征。

常见成员包括 10BASE5（粗同轴）、10BASE2（细同轴）、10BASE-T（双绞线）、10BASE-FL（光纤）。它们共享以太网 MAC 层思想，但物理介质、拓扑和布线方式差异很大。""",
        "how": """**命名规则：**

1. 10：标称速率 10Mbps
2. BASE：基带传输，不是宽带频分复用
3. 后缀：表示介质或物理特性

**学习重点：**
- 10BASE5/10BASE2 是总线型同轴以太网，容易受单点线缆故障影响
- 10BASE-T 使用双绞线和集线器/交换机，形成星型物理拓扑
- 10BASE-FL 使用光纤，适合更远距离和抗电磁干扰场景
- 现代网络基本不用 10BASE 同轴方案，但它们有助于理解以太网从共享介质到交换式网络的演进""",
        "header_fields": [
            {"field": "10BASE5", "size": "10Mbps", "desc": "粗同轴电缆，最大单段约 500m，早期总线型以太网"},
            {"field": "10BASE2", "size": "10Mbps", "desc": "细同轴电缆，最大单段约 185m，使用 BNC/T 型头"},
            {"field": "10BASE-T", "size": "10Mbps", "desc": "双绞线，最大链路 100m，RJ-45，星型物理拓扑"},
            {"field": "10BASE-FL", "size": "10Mbps", "desc": "光纤链路，常见最大约 2km，抗干扰能力强"},
        ],
        "example": """**10BASE 对比：**
```
标准        速率      介质        典型距离      物理拓扑
10BASE5    10Mbps   粗同轴      500m         总线
10BASE2    10Mbps   细同轴      185m         总线
10BASE-T   10Mbps   双绞线      100m         星型
10BASE-FL  10Mbps   光纤        约 2km       点到点/星型
```

**演进方向：**
```
共享同轴总线 -> 集线器星型 -> 交换式以太网 -> 快速/千兆/万兆以太网
```""",
        "use_cases": ["以太网历史学习", "物理层命名规则", "老旧网络维护", "理解共享介质与冲突域"],
        "related": ["Ethernet PHY", "Ethernet", "10BASE-T", "10BASE2", "10BASE5", "10BASE-FL"],
        "tips": [
            "10BASE 系列是物理层标准，不是新的二层帧格式",
            "同轴 10BASE 网络是共享介质，冲突域范围大",
            "10BASE-T 推动以太网走向星型布线和后来的交换式网络",
        ],
    },
    "10BASE-T": {
        "name": "10BASE-T",
        "summary": "10Mbps 双绞线以太网物理层标准",
        "what": """10BASE-T 是基于双绞线的 10Mbps 以太网物理层标准，属于 IEEE 802.3。它使用 RJ-45 接口和两对双绞线，最大链路距离通常为 100 米。

相比早期同轴总线以太网，10BASE-T 的关键变化是物理星型拓扑：终端连接到集线器或交换机，单条线缆故障通常只影响一台设备。""",
        "how": """**工作特点：**

1. 使用基带传输，速率 10Mbps
2. 使用曼彻斯特编码
3. 常用两对双绞线：一对发送，一对接收
4. 早期连接集线器时仍是共享冲突域
5. 连接交换机并全双工时，冲突检测基本不再使用

10BASE-T 是理解现代 RJ-45 以太网布线的基础。""",
        "header_fields": [
            {"field": "速率", "size": "10Mbps", "desc": "标称数据速率"},
            {"field": "介质", "size": "双绞线", "desc": "常见 Cat3 或更高等级线缆"},
            {"field": "距离", "size": "100m", "desc": "单条链路标准最大距离"},
            {"field": "编码", "size": "曼彻斯特", "desc": "每个比特周期中间有跳变，便于时钟恢复"},
        ],
        "example": """**典型连接：**
```
PC --RJ45双绞线-- Hub/Switch

10BASE-T:
速率 10Mbps
最大距离 100m
物理拓扑 星型
逻辑拓扑 取决于 Hub 或 Switch
```""",
        "use_cases": ["老旧设备接入", "以太网物理层学习", "布线基础理解"],
        "related": ["10BASE 系列", "Ethernet PHY", "Ethernet"],
        "tips": [
            "10BASE-T 的 T 表示 Twisted Pair 双绞线",
            "连接集线器时仍可能发生冲突，连接交换机全双工时冲突域被隔离",
            "100BASE-TX、1000BASE-T 都延续了双绞线星型布线思想",
        ],
    },
    "10BASE2": {
        "name": "10BASE2",
        "summary": "10Mbps 细同轴总线型以太网",
        "what": """10BASE2 是早期 10Mbps 细同轴以太网，也常被称为 Thin Ethernet 或 Cheapernet。它使用细同轴电缆、BNC 接头和 T 型连接器，把多台主机串在同一条总线上。

10BASE2 的单段最大长度约 185 米，名字中的 2 常被近似理解为 200 米级别。""",
        "how": """**工作特点：**

1. 所有主机共享同一段同轴介质
2. 两端必须使用终端电阻匹配
3. 任意线缆断开、接头松动或终端异常，都可能影响整段网络
4. 使用 CSMA/CD 处理共享介质冲突

10BASE2 能帮助理解为什么现代以太网从总线拓扑转向交换式星型拓扑。""",
        "header_fields": [
            {"field": "速率", "size": "10Mbps", "desc": "标称数据速率"},
            {"field": "介质", "size": "细同轴", "desc": "RG-58 细同轴电缆"},
            {"field": "距离", "size": "约185m", "desc": "单段最大长度"},
            {"field": "连接", "size": "BNC/T型头", "desc": "总线串接，端点需要终端电阻"},
        ],
        "example": """**10BASE2 总线：**
```
Terminator -- PC -- PC -- PC -- Terminator
              |    |    |
             BNC  BNC  BNC
```

任何一处断开都可能让整段网络异常。""",
        "use_cases": ["早期办公室局域网", "网络历史学习", "共享介质冲突域理解"],
        "related": ["10BASE 系列", "10BASE5", "Ethernet PHY"],
        "tips": [
            "10BASE2 是总线型共享介质，不是现代星型交换网络",
            "两端终端电阻缺失会导致信号反射和通信异常",
            "10BASE2 已基本淘汰，但考试和历史资料中仍常出现",
        ],
    },
    "10BASE5": {
        "name": "10BASE5",
        "summary": "10Mbps 粗同轴早期以太网标准",
        "what": """10BASE5 是最早期的 10Mbps 以太网物理层标准之一，也被称为 Thick Ethernet。它使用粗同轴电缆作为共享总线，单段最大长度约 500 米。

10BASE5 是以太网历史中的经典形态，体现了早期共享介质、总线拓扑和 CSMA/CD 的原始使用场景。""",
        "how": """**工作特点：**

1. 粗同轴电缆作为主干总线
2. 主机通常通过收发器和 AUI 接口接入
3. 所有节点共享同一冲突域
4. 需要严格的端接、电缆长度和节点间距要求

它布线笨重、维护复杂，后来被 10BASE2 和 10BASE-T 逐步取代。""",
        "header_fields": [
            {"field": "速率", "size": "10Mbps", "desc": "标称数据速率"},
            {"field": "介质", "size": "粗同轴", "desc": "Thick coaxial cable"},
            {"field": "距离", "size": "约500m", "desc": "单段最大长度"},
            {"field": "接入", "size": "收发器/AUI", "desc": "早期主机通过外部收发器接入总线"},
        ],
        "example": """**10BASE5 形态：**
```
粗同轴主干 =================================
       |              |              |
   Transceiver    Transceiver    Transceiver
       |              |              |
      Host           Host           Host
```""",
        "use_cases": ["以太网历史学习", "早期园区/实验室主干", "CSMA/CD 原始场景理解"],
        "related": ["10BASE 系列", "10BASE2", "Ethernet PHY"],
        "tips": [
            "10BASE5 的 5 对应 500 米级单段距离",
            "它是共享总线，任意节点发送都可能和其他节点冲突",
            "现代交换式以太网已经不再采用这种布线方式",
        ],
    },
    "10BASE-FL": {
        "name": "10BASE-FL",
        "summary": "10Mbps 光纤以太网物理层标准",
        "what": """10BASE-FL 是 10Mbps 光纤以太网标准，属于 10BASE-F 系列中的常见链路形式。它用光纤承载以太网物理层信号，相比铜缆更适合较远距离和强电磁干扰环境。

虽然现代光纤以太网多使用千兆、万兆或更高速标准，但 10BASE-FL 有助于理解以太网物理层可以运行在不同介质上。""",
        "how": """**工作特点：**

1. 速率 10Mbps
2. 使用光纤点到点链路
3. 常见距离可到约 2km，具体取决于设备和光纤
4. 抗电磁干扰，适合跨楼宇或工业环境

10BASE-FL 不改变以太网帧语义，只改变物理传输介质和信号形式。""",
        "header_fields": [
            {"field": "速率", "size": "10Mbps", "desc": "标称数据速率"},
            {"field": "介质", "size": "光纤", "desc": "使用光信号传输"},
            {"field": "距离", "size": "约2km", "desc": "常见最大距离，依赖设备规格"},
            {"field": "拓扑", "size": "点到点", "desc": "通常连接两个以太网端口或设备"},
        ],
        "example": """**适用场景：**
```
楼宇 A 交换设备 --光纤-- 楼宇 B 交换设备
工业现场设备 --光纤-- 控制室网络
```""",
        "use_cases": ["长距离 10Mbps 链路", "强电磁干扰环境", "老旧光纤以太网维护"],
        "related": ["10BASE 系列", "Ethernet PHY", "Ethernet"],
        "tips": [
            "10BASE-FL 是物理层标准，不改变以太网帧格式",
            "光纤链路抗干扰强，适合跨楼宇和工业环境",
            "现代网络通常使用更高速的光纤以太网标准",
        ],
    },
    "IEEE 802.15": {
        "name": "IEEE 802.15",
        "summary": "无线个人区域网络标准族",
        "what": """IEEE 802.15 是无线个人区域网络（WPAN）相关标准族，覆盖短距离、低功耗或专用无线通信。

蓝牙与 802.15 关系密切；802.15.4 则是 Zigbee、Thread 等低功耗网络技术的基础。""",
        "how": """**常见方向：**

1. 802.15.1：与早期 Bluetooth 相关
2. 802.15.4：低速率、低功耗 WPAN
3. 上层协议可基于它构建传感器网络、智能家居和工业物联网

802.15 更偏物理层和 MAC 层，实际应用还需要上层网络和应用协议。""",
        "header_fields": [
            {"field": "Frame Control", "size": "2字节", "desc": "帧类型、安全、地址模式等"},
            {"field": "Sequence Number", "size": "1字节", "desc": "帧序号"},
            {"field": "Addressing Fields", "size": "可变", "desc": "PAN ID、源/目的地址"},
            {"field": "FCS", "size": "2字节", "desc": "帧校验序列"},
        ],
        "example": """**协议栈关系示例：**
```
应用层
Zigbee / Thread
IEEE 802.15.4 MAC
IEEE 802.15.4 PHY
```""",
        "use_cases": ["蓝牙相关短距通信", "智能家居", "传感器网络", "低功耗物联网"],
        "related": ["Bluetooth", "Wi-Fi"],
        "tips": [
            "802.15 面向个人区域网络，802.11 面向无线局域网",
            "802.15.4 常见特点是低功耗、低速率",
            "学习物联网网络时需要区分链路层标准和上层协议",
        ],
    },
    "差错校验 Checksum/Hamming/CRC": {
        "name": "差错校验 Checksum/Hamming/CRC",
        "summary": "从校验和、奇偶校验、海明码到 CRC 的差错检测与纠错机制",
        "what": """差错校验用于判断数据在传输或存储过程中是否发生了比特错误。网络链路会受到噪声、衰减、碰撞、干扰等影响，接收方不能只相信收到的比特流，需要用额外的冗余信息来发现错误，必要时还要定位并纠正错误。

常见机制可以分成两类：
- 差错检测：只能发现“可能出错”，例如校验和、奇偶校验、CRC/FCS。
- 差错纠正：可以定位并修正部分错误，例如海明码能纠正单比特错误。

在真实网络中，链路层常用 CRC 生成 FCS；IP/TCP/UDP/ICMP 常用校验和；无线、存储、内存等场景还会使用更强的纠错码。""",
        "how": """**基本思想：**

1. 发送方根据原始数据计算一段冗余校验信息。
2. 发送方把数据和校验信息一起发出。
3. 接收方用同样规则重新计算或验证。
4. 如果结果不一致，说明数据大概率在传输中被破坏。
5. 对于只检测不纠错的机制，接收方通常丢弃数据并依赖上层重传；对于纠错码，可在能力范围内直接修复。

不同算法的取舍不同：校验和计算简单但检错能力较弱；海明码适合演示和处理单比特纠错；CRC 对突发错误检出能力强，因此常用于以太网、PPP、HDLC 等链路层协议。""",
        "algorithms": [
            {
                "name": "校验和 Checksum",
                "type": "差错检测",
                "desc": "把数据按固定宽度分组后求和，再取反或取低位作为校验值。接收方重新求和，如果结果不满足约定条件，则认为数据损坏。IPv4 首部、TCP、UDP、ICMP 都使用类似思想。",
                "steps": [
                    "把数据切成 16 bit 等固定宽度的字",
                    "按一补码加法累加所有字",
                    "把进位回卷加到低位",
                    "对最终结果取反，得到校验和",
                    "接收方包含校验和一起累加，结果应为全 1"
                ],
                "example": "数据字: 0x1234, 0x5678\n求和: 0x68ac\n取反: 0x9753\n发送: 数据 + 0x9753",
            },
            {
                "name": "奇偶校验 Parity",
                "type": "差错检测",
                "desc": "增加 1 个校验位，让 1 的个数保持奇数或偶数。它能检测单比特错误，但无法可靠检测两个比特同时翻转，也不能定位错误。",
                "steps": [
                    "统计数据中 1 的个数",
                    "按偶校验或奇校验规则补一个校验位",
                    "接收方再次统计 1 的个数",
                    "奇偶性不符合约定则判定出错"
                ],
                "example": "数据 1011001 有 4 个 1\n偶校验位为 0，发送 10110010\n如果收到 10100010，1 的个数变为 3，检测到错误",
            },
            {
                "name": "海明码 Hamming Code",
                "type": "差错纠正",
                "desc": "在 1、2、4、8 等 2 的幂位置放置校验位，让每个数据位被多个校验位覆盖。接收方通过综合症 syndrome 判断错误位位置，可纠正单比特错误，配合整体奇偶校验还能检测双比特错误。",
                "steps": [
                    "确定需要的校验位数量 r，使 2^r >= m + r + 1",
                    "把校验位放在 1、2、4、8 等位置",
                    "每个校验位覆盖位置编号二进制中对应位为 1 的比特",
                    "接收方重新计算各校验位是否匹配",
                    "把不匹配校验位编号相加，得到出错位置"
                ],
                "example": "若第 1 位和第 4 位校验失败，syndrome = 1 + 4 = 5\n说明第 5 位出错，翻转第 5 位即可修正单比特错误",
            },
            {
                "name": "CRC 循环冗余校验",
                "type": "差错检测",
                "desc": "把比特串看作二进制多项式，用生成多项式做模 2 除法，余数就是 CRC。CRC 对连续突发错误非常敏感，是以太网 FCS 的核心。",
                "steps": [
                    "选择生成多项式 G，例如 CRC-32 使用 32 位生成多项式",
                    "在原始数据后补 r 个 0，r 是 G 的阶数",
                    "用模 2 除法计算余数，模 2 减法等价于 XOR",
                    "把余数附加到数据后发送",
                    "接收方用同一 G 相除，余数为 0 则通过校验"
                ],
                "example": "数据: 1101011011\n生成多项式: 10011\n余数: 1110\n发送比特串: 1101011011 1110",
            },
        ],
        "header_fields": [
            {"field": "Checksum", "size": "常见 16bit", "desc": "IP、TCP、UDP、ICMP 等协议常见字段，用于检测头部或载荷损坏"},
            {"field": "Parity bit", "size": "1bit", "desc": "奇偶校验位，适合教学和简单链路"},
            {"field": "Hamming parity bits", "size": "按数据长度变化", "desc": "海明码校验位，用于定位并纠正单比特错误"},
            {"field": "FCS/CRC", "size": "常见 16bit 或 32bit", "desc": "链路层帧校验序列，以太网常用 CRC-32"},
        ],
        "example": """**以太网帧中的 CRC/FCS：**
```
Destination MAC | Source MAC | Type/Length | Payload | FCS
                                                    ^ CRC-32
```

接收网卡会对收到的帧重新计算 CRC。如果计算结果与 FCS 不匹配，该帧会被丢弃。以太网链路层通常不做端到端重传，可靠性通常由 TCP 等上层机制补足。

**考试判断：**
```
校验和：简单、快，检错能力有限
海明码：能纠正单比特错误
CRC：突发错误检测强，常见于链路层 FCS
```""",
        "use_cases": [
            "以太网、PPP、HDLC 帧的 FCS 校验",
            "IPv4、TCP、UDP、ICMP 报文校验和",
            "内存 ECC 和存储系统的单比特纠错",
            "串口、无线、传感器链路中的简单错误检测",
        ],
        "related": ["Ethernet", "PPP", "HDLC", "IPv4", "TCP", "UDP", "ICMP"],
        "tips": [
            "CRC 是差错检测，不是加密，也不能证明数据没有被恶意篡改",
            "海明码的经典能力是纠正单比特错误，扩展后可检测双比特错误",
            "校验失败后的处理取决于协议：链路层常丢弃，可靠传输由上层重传",
            "IPv6 头部没有首部校验和，依赖链路层和传输层等机制",
        ],
    },
    "流量整形与拥塞控制 Traffic Shaping/Congestion Control": {
        "name": "流量整形与拥塞控制 Traffic Shaping/Congestion Control",
        "summary": "理解流量整形、限速、排队、QoS 与 TCP 拥塞控制如何共同避免网络过载",
        "what": """流量整形和拥塞控制都在解决同一个核心问题：发送的数据不要长期超过网络路径能够承载的容量。

**流量整形（Traffic Shaping）**通常发生在主机、网关、路由器、防火墙或运营商边界设备上。它主动控制流量发出的节奏，把突发流量平滑成更稳定的速率，常见机制包括令牌桶、漏桶、队列调度和 QoS 策略。

**拥塞控制（Congestion Control）**通常强调端到端或路径级反馈。TCP 会根据 ACK、丢包、RTT、重复 ACK 等信号调整拥塞窗口 cwnd；网络设备也可以通过队列管理、丢包、ECN 标记等方式向端系统反馈拥塞。

它们和“流量控制”不同：流量控制保护接收方缓冲区，拥塞控制保护网络路径容量，流量整形则是本地策略主动塑形。""",
        "how": """**典型工作过程：**

1. 设备先按五元组、DSCP、VLAN PCP、应用或接口识别流量。
2. 根据策略把流量分入不同队列，例如语音、视频、普通数据、备份流量。
3. 整形器用令牌桶或漏桶控制发送速率，允许有限突发但限制长期平均速率。
4. 队列调度器决定下一次发送哪个队列的数据，例如严格优先级、加权轮询、WFQ。
5. 如果队列持续变长，设备可能丢包、提前丢包（AQM/RED）或使用 ECN 标记拥塞。
6. TCP 发送方根据反馈调整 cwnd：慢启动、拥塞避免、快重传、快恢复，现代系统还可能使用 CUBIC 或 BBR。

流量整形更像“入口处控速”，拥塞控制更像“根据路径反馈调速”。实际网络里二者常一起使用：边界设备限制流量曲线，端系统根据拥塞信号自适应。""",
        "algorithms": [
            {
                "name": "令牌桶 Token Bucket",
                "type": "流量整形/限速",
                "desc": "系统按固定速率向桶中放入令牌，发送数据时消耗令牌。桶容量决定可允许的突发大小，令牌生成速率决定长期平均速率。",
                "steps": [
                    "设定令牌生成速率 r 和桶容量 B",
                    "每隔一段时间向桶中加入令牌，最多不超过 B",
                    "数据包到达时按字节数消耗令牌",
                    "令牌足够则立即发送，不足则排队、等待或丢弃",
                    "长期速率受 r 限制，短时突发受 B 限制"
                ],
                "example": "令牌速率 10Mbps，桶容量 1MB\n普通流量按 10Mbps 平滑发送\n短时间可突发最多约 1MB",
            },
            {
                "name": "漏桶 Leaky Bucket",
                "type": "流量整形",
                "desc": "把突发流量先放入缓冲队列，再按恒定速率漏出。它能强力平滑流量，但突发过大时队列会溢出。",
                "steps": [
                    "输入流量进入队列",
                    "队列按固定速率输出数据包",
                    "队列未满时吸收突发",
                    "队列满时后续数据被丢弃或标记",
                    "输出曲线比输入曲线更平滑"
                ],
                "example": "输入瞬间到达 100 个包\n漏桶每毫秒发 1 个包\n队列容量不足时，后到的包会被丢弃",
            },
            {
                "name": "AQM/RED 主动队列管理",
                "type": "拥塞预警",
                "desc": "队列还没完全满时就随机丢弃或标记部分包，提前通知端系统降速，避免所有流同时在队列满时大规模丢包。",
                "steps": [
                    "持续观察平均队列长度",
                    "低于最小阈值时正常转发",
                    "超过阈值后按概率丢弃或 ECN 标记",
                    "队列越长，标记或丢弃概率越高",
                    "端系统感知拥塞后降低发送速率"
                ],
                "example": "队列开始增长时先标记少量 ECN\nTCP 收到拥塞反馈后降低 cwnd\n避免队列撑满造成长延迟和集中丢包",
            },
            {
                "name": "TCP 拥塞窗口 cwnd",
                "type": "端到端拥塞控制",
                "desc": "TCP 发送方用 cwnd 限制未确认数据量。收到 ACK 说明路径暂时可承载更多数据，丢包、超时或 ECN 则说明可能拥塞，需要降速。",
                "steps": [
                    "连接开始进入慢启动，cwnd 从较小值快速增长",
                    "达到 ssthresh 后进入拥塞避免，窗口增长变慢",
                    "收到 3 个重复 ACK 时触发快重传",
                    "发生超时或拥塞反馈时降低 cwnd 和 ssthresh",
                    "根据新 ACK 逐步恢复发送速率"
                ],
                "example": "cwnd: 1 -> 2 -> 4 -> 8 -> 16 MSS\n发现丢包后 ssthresh = cwnd/2\n随后进入拥塞避免线性增长",
            },
        ],
        "header_fields": [
            {"field": "DSCP/TOS", "size": "IPv4/IPv6 首部字段", "desc": "用于区分服务等级，给 QoS 分类和排队策略提供依据"},
            {"field": "ECN", "size": "2bit", "desc": "显式拥塞通知，允许网络设备标记拥塞而不是直接丢包"},
            {"field": "VLAN PCP", "size": "3bit", "desc": "802.1Q 标签中的二层优先级字段，常用于局域网 CoS"},
            {"field": "cwnd", "size": "发送方状态", "desc": "TCP 拥塞窗口，限制当前可在网络中飞行的未确认数据量"},
            {"field": "ssthresh", "size": "发送方状态", "desc": "慢启动阈值，决定 TCP 从慢启动切换到拥塞避免的位置"},
        ],
        "example": """**边界整形示例：**
```
办公网出口 100Mbps
视频会议队列: 保底 30Mbps，低延迟优先
普通 Web:     共享剩余带宽
备份同步:     整形到 20Mbps，允许夜间放宽
```

**TCP 感知拥塞：**
```
队列增长 -> 丢包或 ECN 标记
TCP 发送方降低 cwnd
发送速率下降，队列逐步排空
```

**容易混淆的三个概念：**
```
流量控制: 接收方别被发太快压垮
拥塞控制: 网络路径别被发太快压垮
流量整形: 设备按策略主动控制发送曲线
```""",
        "use_cases": [
            "企业出口带宽管理和限速",
            "语音、视频会议等低延迟业务优先保障",
            "备份、同步、下载等大流量业务削峰",
            "运营商接入网络的用户速率控制",
            "TCP/QUIC 在互联网路径上的自适应降速",
        ],
        "related": ["TCP", "UDP", "IPv4", "IPv6", "VLAN", "802.1p"],
        "tips": [
            "流量整形通常会增加一点排队延迟，但可以减少突发造成的丢包",
            "限速 policing 常直接丢弃超额流量；整形 shaping 通常先排队再平滑发送",
            "拥塞控制不是 TCP 独有思想，但 TCP 是经典考试重点",
            "QoS 标记本身不保证优先级，必须有设备策略真正按标记排队和调度",
            "Bufferbloat 是队列过深导致的高延迟问题，不是带宽不足本身",
        ],
    },
    "路由算法 Routing Algorithms": {
        "name": "路由算法 Routing Algorithms",
        "summary": "从最长前缀匹配到距离向量、链路状态、路径向量和 ECMP 的路由算法总览",
        "what": """路由算法用于回答两个问题：目的地址应该匹配哪条路由，以及有多条可选路径时应该走哪一条。

在单台路由器上，转发平面通常先做**最长前缀匹配**，选择最精确的目的网段；在路由协议中，控制平面会用不同算法学习、比较和收敛路径。

常见路由算法可以分为几类：
- 静态/默认路由：人工配置，简单稳定，但不能自动适应拓扑变化。
- 距离向量：每台路由器只知道邻居告诉自己的距离，例如 RIP，核心思想来自 Bellman-Ford。
- 链路状态：所有路由器同步拓扑数据库，各自运行 SPF/Dijkstra，例如 OSPF、IS-IS。
- 路径向量：路由携带经过的 AS 路径和策略属性，例如 BGP。
- 等价多路径：多条代价相同的路径同时转发，例如 ECMP。

学习路由算法时要同时关注三个指标：选路是否正确、收敛是否够快、是否容易形成环路或被策略影响。""",
        "how": """**路由决策的一般顺序：**

1. 收到目的 IP，先在路由表中查找匹配前缀。
2. 多条前缀同时匹配时，选择最长前缀，也就是掩码最长的一条。
3. 如果同一前缀来自多个来源，比较管理距离或协议优先级。
4. 同一协议内再比较度量值，例如 hop count、cost、带宽、延迟或 BGP 属性。
5. 如果多条路径等价，可能启用 ECMP 分流。
6. 选出下一跳和出接口后，交给二层封装转发。

动态路由协议的差异主要在“如何知道路径”和“如何避免错误路径”：距离向量靠邻居迭代更新，链路状态靠全网拓扑计算，路径向量靠携带路径属性和策略选路。""",
        "algorithms": [
            {
                "name": "最长前缀匹配 Longest Prefix Match",
                "type": "转发查表算法",
                "desc": "当一个目的 IP 同时匹配多条路由时，选择前缀长度最长、最具体的一条。这是 IP 转发的基础规则。",
                "steps": [
                    "把目的 IP 与路由表中各前缀按掩码匹配",
                    "筛出所有能匹配的路由",
                    "选择掩码位数最长的一条",
                    "如果仍有多条候选，再比较优先级、度量值或 ECMP",
                    "使用该路由的下一跳和出接口转发"
                ],
                "example": "目的 IP: 10.1.2.99\n候选: 10.0.0.0/8, 10.1.0.0/16, 10.1.2.0/24\n选择: 10.1.2.0/24",
            },
            {
                "name": "距离向量 Distance Vector",
                "type": "动态路由算法",
                "desc": "每台路由器只与邻居交换到各目的网络的距离和下一跳，通过不断迭代收敛。RIP 是经典距离向量协议，度量值是跳数。",
                "steps": [
                    "每台路由器维护目的网络、距离、下一跳",
                    "周期性或触发式向邻居通告自己的路由表",
                    "收到邻居通告后，把邻居距离加上到邻居的代价",
                    "如果新路径更优，则更新自己的路由表",
                    "通过水平分割、毒性逆转、最大跳数等机制减少环路"
                ],
                "example": "A 到 N 不知道路径\nB 告诉 A: 我到 N 的距离是 2\nA 到 B 代价是 1\nA 更新: 到 N 距离 3，下一跳 B",
            },
            {
                "name": "Bellman-Ford",
                "type": "距离向量核心算法",
                "desc": "Bellman-Ford 通过反复松弛边来求最短路径，可以处理逐跳传播的信息。距离向量路由协议可看作它的分布式版本。",
                "steps": [
                    "初始化源点距离为 0，其他节点为无穷大",
                    "反复遍历所有边并尝试松弛距离",
                    "如果经过某邻居的距离更小，则更新距离和前驱",
                    "最多进行 V-1 轮后得到最短路径",
                    "若仍可松弛，说明存在负权环；网络路由通常避免负代价"
                ],
                "example": "若 dist[A]=0，边 A-B=1，B-C=2\n第一轮得到 dist[B]=1\n第二轮得到 dist[C]=3",
            },
            {
                "name": "链路状态 Link State / Dijkstra SPF",
                "type": "动态路由算法",
                "desc": "每台路由器向全区域泛洪链路状态信息，构建相同的拓扑数据库，然后以自己为根运行 Dijkstra，生成最短路径树。OSPF 和 IS-IS 属于这一类。",
                "steps": [
                    "发现邻居并测量链路代价",
                    "生成链路状态通告，描述自己连接了哪些邻居和网络",
                    "在区域内泛洪链路状态信息",
                    "所有路由器构建一致的链路状态数据库",
                    "每台路由器独立运行 Dijkstra，计算最短路径树",
                    "把最短路径转换为路由表项"
                ],
                "example": "A-B cost 1，B-C cost 1，A-C cost 5\nA 到 C 的 SPF 结果选择 A-B-C，总 cost 2",
            },
            {
                "name": "路径向量 Path Vector",
                "type": "域间路由算法",
                "desc": "路径向量路由不仅通告可达性，还携带路径经过的自治系统和策略属性。BGP 使用路径向量，核心不是简单最短路径，而是策略优先。",
                "steps": [
                    "BGP 邻居通告可达前缀和路径属性",
                    "AS_PATH 记录经过的自治系统，用于防环和策略判断",
                    "本地按 LOCAL_PREF、AS_PATH、MED、eBGP/iBGP 等属性比较路径",
                    "选出最佳路径后安装到路由表并继续向邻居传播",
                    "策略可改变流量方向，不一定选择物理最短路径"
                ],
                "example": "到 203.0.113.0/24 有两条路径\n路径1: AS_PATH 64501 64510\n路径2: AS_PATH 64502 64503 64510\n若其他属性相同，通常更短 AS_PATH 更优",
            },
            {
                "name": "ECMP Equal-Cost Multi-Path",
                "type": "多路径转发",
                "desc": "当多条路径的代价相同，路由器可以把流量分担到多个下一跳。实际设备通常按五元组哈希，让同一连接保持在同一路径上，避免乱序。",
                "steps": [
                    "路由协议计算出多个等价下一跳",
                    "路由表保留多条同成本路径",
                    "转发时对源/目的 IP、端口、协议等字段做哈希",
                    "根据哈希结果选择其中一个下一跳",
                    "链路变化后重新计算并调整分流"
                ],
                "example": "R1 到 10.2.0.0/16 有 R2 和 R3 两条 cost=10 路径\n开启 ECMP 后，不同流可分别走 R2 或 R3",
            },
        ],
        "header_fields": [
            {"field": "Prefix", "size": "可变", "desc": "目的网络前缀，例如 10.1.2.0/24，用于最长前缀匹配"},
            {"field": "Next Hop", "size": "IP 地址", "desc": "到达目的网络应交付给的下一跳路由器"},
            {"field": "Metric/Cost", "size": "协议相关", "desc": "协议内部比较路径优劣的度量值"},
            {"field": "Administrative Distance", "size": "本地优先级", "desc": "同一前缀来自不同路由来源时的可信度比较"},
            {"field": "AS_PATH", "size": "BGP 属性", "desc": "BGP 路由经过的 AS 序列，用于防环和选路"},
        ],
        "example": """**路由表选择示例：**
```
目的地址: 192.168.10.37

0.0.0.0/0        via R1
192.168.0.0/16   via R2
192.168.10.0/24  via R3

结果: 选择 192.168.10.0/24 via R3
原因: /24 是最长前缀匹配
```

**协议与算法对应：**
```
RIP      -> 距离向量，Bellman-Ford 思想，按跳数
OSPF     -> 链路状态，Dijkstra/SPF，按 cost
IS-IS    -> 链路状态，SPF，常见于运营商网络
BGP      -> 路径向量，策略选路，按属性决策
静态路由 -> 人工指定，简单但不自动收敛
```""",
        "use_cases": [
            "理解路由表查找和下一跳选择",
            "区分 RIP、OSPF、IS-IS、BGP 的算法类别",
            "分析动态路由收敛、环路和故障切换",
            "设计企业网和运营商网络的路由策略",
            "排查最长前缀、管理距离、度量值导致的选路异常",
        ],
        "related": ["IPv4", "IPv6", "OSPF", "BGP", "ICMP"],
        "tips": [
            "转发时先看最长前缀，不是先看度量值",
            "管理距离比较不同来源的可信度，metric 比较同一协议内的路径优劣",
            "距离向量简单但收敛较慢，容易出现计数到无穷等问题",
            "链路状态收敛快，但需要维护拓扑数据库并消耗更多 CPU/内存",
            "BGP 不是最短路径协议，它更强调策略、可控性和 AS 间自治",
        ],
    },
    "无线网络 Wi-Fi Advanced": {
        "name": "无线网络 Wi-Fi Advanced",
        "summary": "802.11 关联认证、CSMA/CA、信道规划、漫游与 WPA2/WPA3 安全",
        "what": """无线网络不是“没有网线的以太网”。Wi-Fi 运行在共享的无线介质上，信号会受距离、墙体、干扰、信道重叠、终端能力和 AP 负载影响。

系统学习无线网络需要同时看四件事：终端如何发现并关联 AP、多个终端如何竞争空口、如何选择信道和功率、如何用 WPA2/WPA3 保护接入安全。""",
        "how": """**典型接入流程：**

1. 终端扫描 Beacon 或主动发送 Probe Request。
2. 选择 SSID/BSSID、频段、信道和信号质量更合适的 AP。
3. 进行 802.11 Authentication 和 Association。
4. 使用 WPA2/WPA3 时继续完成密钥协商。
5. 获取 IP 配置，通常随后触发 DHCP 和 ARP。

无线排障要同时看信号强度、噪声、重传率、信道利用率、认证失败和 DHCP 是否成功。""",
        "algorithms": [
            {
                "name": "CSMA/CA",
                "type": "介质访问",
                "desc": "无线终端发送前先侦听信道，信道忙则退避等待。它尽量避免碰撞，而不是像早期共享以太网那样检测碰撞。",
                "steps": ["侦听信道", "空闲则等待 DIFS", "随机退避计时", "计时归零后发送", "等待 ACK，失败则扩大退避窗口"],
                "example": "多个终端同时要发包时，随机退避可降低同时发送的概率。",
            },
            {
                "name": "漫游 Roaming",
                "type": "移动接入",
                "desc": "终端在多个 AP 之间切换，目标是保持连接质量。802.11k/v/r 可改善邻居发现、漫游建议和快速切换。",
                "steps": ["监测当前 AP 信号和质量", "扫描候选 AP", "重新关联到新 AP", "更新二层路径和安全上下文", "继续 IP 会话"],
                "example": "语音终端从会议室移动到走廊时，快速漫游能减少通话中断。",
            },
        ],
        "header_fields": [
            {"field": "SSID", "size": "可变", "desc": "无线网络名称"},
            {"field": "BSSID", "size": "48bit", "desc": "AP 射频接口的 MAC 地址"},
            {"field": "Channel", "size": "频段相关", "desc": "2.4GHz、5GHz、6GHz 中的工作信道"},
            {"field": "RSSI/SNR", "size": "测量值", "desc": "信号强度和信噪比，影响速率和稳定性"},
            {"field": "RSN/WPA", "size": "信息元素", "desc": "安全能力和加密套件声明"},
        ],
        "example": """**常见无线排查路径：**
```
看是否能发现 SSID
看关联/认证是否成功
看 DHCP 是否拿到地址
看 RSSI、SNR、信道利用率和重传率
看是否存在同频干扰或 AP 负载过高
```""",
        "use_cases": ["企业无线接入", "会议室高密场景", "仓储扫码终端", "校园无线漫游", "家庭 Wi-Fi 排障"],
        "related": ["Wi-Fi", "802.1X", "DHCP", "ARP"],
        "tips": [
            "2.4GHz 覆盖远但拥挤，5GHz/6GHz 信道多但穿墙弱",
            "Wi-Fi 速率显示值不等于实际吞吐量",
            "无线问题经常表现为 DHCP 慢、丢包、抖动和重传率高",
        ],
    },
    "网络安全体系 Network Security": {
        "name": "网络安全体系 Network Security",
        "summary": "ACL、防火墙状态表、VPN、TLS、DNSSEC、零信任与常见网络攻击面",
        "what": """网络安全体系不是单个协议，而是一组分层控制：边界访问控制、连接状态跟踪、加密隧道、身份认证、完整性验证、日志审计和最小权限策略。

学习时要把“阻断谁”“允许谁”“如何验证身份”“如何保护传输”“如何发现异常”分开看。""",
        "how": """**典型防护链路：**

1. ACL 或安全组先按五元组过滤流量。
2. 有状态防火墙根据连接状态允许返回流量。
3. VPN 或 TLS 提供加密、认证和完整性。
4. DNSSEC、证书链、签名机制验证数据来源。
5. 日志、流量镜像、IDS/IPS 和 SIEM 用于检测异常。
6. 零信任架构把访问决策绑定到身份、设备、上下文和最小权限。""",
        "algorithms": [
            {
                "name": "状态表 Stateful Inspection",
                "type": "防火墙",
                "desc": "防火墙记录连接五元组和状态，只允许属于已建立连接的返回流量通过。",
                "steps": ["新连接命中策略", "建立状态表项", "返回流量匹配状态", "连接结束或超时后删除表项"],
                "example": "内网发起 TCP 443 连接后，外部服务器返回的 SYN/ACK 被允许通过。",
            },
            {
                "name": "零信任访问",
                "type": "访问控制",
                "desc": "不默认信任内网位置，而是每次访问都评估身份、设备状态、风险和资源权限。",
                "steps": ["验证用户身份", "检查设备合规", "评估访问上下文", "授予最小权限", "持续监控会话"],
                "example": "同一用户在受管设备上可访问后台，在未知设备上只允许只读或拒绝。",
            },
        ],
        "header_fields": [
            {"field": "ACL Rule", "size": "策略项", "desc": "源、目的、协议、端口、动作"},
            {"field": "State Table", "size": "动态表", "desc": "记录连接状态和超时"},
            {"field": "Certificate Chain", "size": "可变", "desc": "TLS 身份认证依据"},
            {"field": "IPSec SA", "size": "协商结果", "desc": "VPN 加密和完整性参数"},
        ],
        "example": """**排查安全策略时先问：**
```
DNS 是否正常
三层路由是否可达
目标端口是否被 ACL/安全组允许
防火墙状态表是否建立
TLS 证书链和主机名是否匹配
```""",
        "use_cases": ["企业边界防护", "云安全组设计", "VPN 远程访问", "内网分段", "证书与 DNS 完整性保护"],
        "related": ["IPSec", "SSL/TLS", "DNS", "TCP", "UDP"],
        "tips": [
            "ICMP 可达不代表 TCP/UDP 端口可达",
            "安全组和 ACL 常见问题是方向、源地址、端口和优先级",
            "TLS 保护传输内容，但不替代业务鉴权",
        ],
    },
    "现代网络架构 Modern Web Networking": {
        "name": "现代网络架构 Modern Web Networking",
        "summary": "CDN、反向代理、负载均衡、Anycast、HTTP/3、服务网格与边缘分发",
        "what": """现代 Web 访问通常不是“浏览器直接连源站”。真实链路可能经过 DNS 调度、CDN 边缘节点、Anycast、反向代理、负载均衡、网关、服务网格和后端服务。

这些组件的目标是降低延迟、提升可用性、分摊压力、集中安全控制和支持灰度发布。""",
        "how": """**一次现代 HTTPS 访问可能经过：**

1. DNS 或 DoH 查询域名，CDN 返回就近节点。
2. 用户连接 Anycast 或边缘 IP。
3. 边缘节点完成 TLS、缓存命中或回源。
4. 反向代理根据 Host、路径、Header 路由请求。
5. 负载均衡器选择后端实例。
6. 服务网格处理服务间 mTLS、重试、熔断和观测。

排障时要区分客户端到边缘、边缘到源站、网关到后端、后端服务内部这几段。""",
        "algorithms": [
            {
                "name": "负载均衡算法",
                "type": "流量分发",
                "desc": "常见算法包括轮询、加权轮询、最少连接、源地址哈希和一致性哈希。",
                "steps": ["接收请求", "筛选健康后端", "按算法选择实例", "转发请求", "记录健康与延迟指标"],
                "example": "源地址哈希可提高会话粘性，一致性哈希常用于缓存节点选择。",
            },
            {
                "name": "Anycast",
                "type": "路由调度",
                "desc": "多个地点宣告同一 IP，互联网路由通常把用户导向拓扑上最近或最优的节点。",
                "steps": ["多个节点宣告同一前缀", "BGP 选择路径", "用户连接最近节点", "故障节点撤销路由", "流量转移到其他节点"],
                "example": "公共 DNS 和 CDN 常使用 Anycast 提升就近访问和容灾能力。",
            },
        ],
        "header_fields": [
            {"field": "Host/SNI", "size": "可变", "desc": "同一 IP 上区分站点和证书"},
            {"field": "X-Forwarded-For", "size": "HTTP 头", "desc": "代理链路上传递原始客户端 IP"},
            {"field": "ALPN", "size": "TLS 扩展", "desc": "协商 HTTP/1.1、HTTP/2、HTTP/3"},
            {"field": "Alt-Svc", "size": "HTTP 头", "desc": "提示客户端可切换到 HTTP/3 等替代服务"},
        ],
        "example": """**502 定位思路：**
```
客户端能连 CDN/网关
网关返回 502
说明问题通常在网关到 upstream 后端之间
继续查反向代理日志、后端端口和健康检查
```""",
        "use_cases": ["大型 Web 站点", "API 网关", "CDN 加速", "灰度发布", "微服务东西向通信"],
        "related": ["DNS", "HTTP/HTTPS", "SSL/TLS", "TCP", "UDP"],
        "tips": [
            "CDN 命中缓存时，请求可能不会到源站",
            "HTTP 502/504 常指向代理到上游链路问题",
            "Anycast 是路由层调度，不是 HTTP 重定向",
        ],
    },
    "网络性能 Performance Troubleshooting": {
        "name": "网络性能 Performance Troubleshooting",
        "summary": "RTT、带宽、BDP、吞吐量、抖动、丢包、重传与 bufferbloat 的性能分析",
        "what": """网络“慢”不是单一问题。可能是带宽不足、RTT 高、窗口太小、丢包重传、DNS 慢、TLS 握手慢、服务器处理慢、队列过深或无线重传率高。

性能排查的关键是把延迟、吞吐、丢包、抖动和应用响应时间分开测量。""",
        "how": """**常用排查路径：**

1. 用 ping 或 mtr 看基础 RTT、抖动和丢包。
2. 用 traceroute 看路径变化和异常跳点。
3. 用 curl 分解 DNS、TCP、TLS、TTFB 和总耗时。
4. 用抓包看 TCP 重传、窗口、MSS、乱序和拥塞信号。
5. 用带宽测试区分链路容量和应用服务瓶颈。
6. 检查队列、QoS、无线信号、代理和后端处理时间。""",
        "algorithms": [
            {
                "name": "BDP 带宽时延积",
                "type": "容量估算",
                "desc": "BDP=带宽×RTT，表示链路管道中可容纳的数据量。高 BDP 网络需要足够窗口才能跑满带宽。",
                "steps": ["测量路径带宽", "测量 RTT", "计算带宽乘以 RTT", "对比 TCP 窗口和缓冲区", "判断是否受窗口限制"],
                "example": "1Gbps × 80ms ≈ 10MB，窗口明显小于 10MB 时难以跑满带宽。",
            },
            {
                "name": "Bufferbloat 识别",
                "type": "队列延迟",
                "desc": "队列过深会让丢包少但延迟飙升，交互业务明显变卡。",
                "steps": ["空闲时测 RTT", "满载上传/下载时再测 RTT", "观察延迟是否大幅上升", "检查队列和 QoS", "使用 AQM 或整形降低排队延迟"],
                "example": "空闲 ping 20ms，上传满载后 ping 800ms，常见于上行队列过深。",
            },
        ],
        "header_fields": [
            {"field": "RTT", "size": "时间", "desc": "往返时延"},
            {"field": "Jitter", "size": "时间变化", "desc": "延迟波动，影响语音视频"},
            {"field": "Loss", "size": "百分比", "desc": "丢包率，影响重传和吞吐"},
            {"field": "Throughput", "size": "速率", "desc": "实际有效吞吐"},
            {"field": "TTFB", "size": "时间", "desc": "首字节时间，常用于 Web 性能分析"},
        ],
        "example": """**curl 分解耗时：**
```
time_namelookup   DNS
time_connect      TCP
time_appconnect   TLS
time_starttransfer 首字节
time_total        总耗时
```""",
        "use_cases": ["网页加载慢", "跨国链路吞吐低", "视频会议卡顿", "无线网络不稳定", "备份同步速度低"],
        "related": ["TCP", "流量整形与拥塞控制 Traffic Shaping/Congestion Control", "Wi-Fi", "HTTP/HTTPS"],
        "tips": [
            "带宽高不等于延迟低",
            "少量丢包就可能显著降低 TCP 吞吐",
            "先分段测量，再判断是网络、代理还是应用瓶颈",
        ],
    },
    "网络工具 Network Tools": {
        "name": "网络工具 Network Tools",
        "summary": "ping、traceroute、dig/nslookup、curl、tcpdump/Wireshark、ss/netstat 的系统使用方法",
        "what": """网络工具是把分层模型落到现实排障的桥梁。每个工具回答的问题不同：DNS 是否正常、IP 是否可达、端口是否可连、TLS 是否可信、HTTP 返回什么、内核连接状态如何、抓包里真实发生了什么。""",
        "how": """**工具选择：**

1. 域名问题：dig、nslookup。
2. 三层连通性：ping、traceroute、mtr。
3. 端口连通性：curl、Test-NetConnection、nc。
4. TLS 证书：openssl s_client、curl -v。
5. 本机连接和监听：ss、netstat、lsof。
6. 报文级证据：tcpdump、Wireshark。

排障时优先保留命令、时间、目标、返回码和关键报文字段，避免只凭现象猜测。""",
        "algorithms": [
            {
                "name": "分层排障法",
                "type": "排障流程",
                "desc": "从 DNS、IP、TCP/TLS、HTTP、应用逐层验证，找到第一个失败点。",
                "steps": ["解析域名", "验证路由可达", "验证端口可连", "验证 TLS", "查看 HTTP 状态", "查看服务端日志"],
                "example": "DNS 正常但 TCP 443 超时，优先查防火墙、安全组和路由。",
            },
        ],
        "header_fields": [
            {"field": "ping", "size": "ICMP", "desc": "测试基础可达性和 RTT"},
            {"field": "traceroute/tracert", "size": "路径探测", "desc": "观察沿途跳点"},
            {"field": "dig/nslookup", "size": "DNS", "desc": "查询解析记录"},
            {"field": "curl -v", "size": "应用探测", "desc": "分解 DNS、TCP、TLS、HTTP"},
            {"field": "tcpdump/Wireshark", "size": "抓包", "desc": "获取报文级证据"},
        ],
        "example": """**常用命令组合：**
```
dig example.com
ping 93.184.216.34
tracert 93.184.216.34
curl -v https://example.com
netstat -ano | findstr :443
tcpdump -i eth0 host 93.184.216.34
```""",
        "use_cases": ["日常网络排障", "接口故障定位", "证书问题定位", "抓包学习", "服务发布验证"],
        "related": ["ICMP", "DNS", "TCP", "SSL/TLS", "HTTP/HTTPS"],
        "tips": [
            "ping 不通不一定代表服务不可用，很多网络会屏蔽 ICMP",
            "curl -v 是定位 Web 链路最实用的单工具之一",
            "抓包要同时过滤源/目的地址和端口，减少噪声",
        ],
    },
}
