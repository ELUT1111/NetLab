"""Comprehensive protocol teaching data — keyed by protocol name."""

PROTOCOL_DETAILS = {
    # ══════════════════════════════════════════════════════════════
    #  APPLICATION LAYER (OSI 7 / TCP/IP 4)
    # ══════════════════════════════════════════════════════════════

    "HTTP/HTTPS": {
        "name": "HTTP/HTTPS",
        "summary": "超文本传输协议，Web 的基础协议",
        "what": """HTTP（HyperText Transfer Protocol）是万维网的基础协议，用于在 Web 浏览器和 Web 服务器之间传输超文本（HTML、图片、视频等）。

HTTPS = HTTP + TLS/SSL 加密层，在 HTTP 的基础上增加了身份验证和数据加密，保证数据在传输过程中不被窃听和篡改。

**关键特性：**
- 基于请求-响应模型（客户端发请求，服务器回响应）
- 无状态协议（每次请求独立，不保留之前的状态）
- 默认端口：HTTP 80，HTTPS 443
- 基于 TCP 传输，保证可靠""",
        "how": """**HTTP 通信过程：**

1. **建立 TCP 连接**：客户端通过三次握手与服务器建立 TCP 连接
2. **发送 HTTP 请求**：客户端发送请求行 + 请求头 + 请求体
3. **服务器处理**：服务器解析请求，处理业务逻辑
4. **返回 HTTP 响应**：服务器返回状态行 + 响应头 + 响应体
5. **关闭或保持连接**：根据 Connection 头决定是否关闭

**HTTPS 额外步骤（在 TCP 握手之后）：**
1. **TLS 握手**：客户端发送支持的加密套件列表
2. **证书验证**：服务器发送数字证书，客户端验证
3. **密钥交换**：双方协商出对称加密密钥
4. **加密通信**：后续所有数据使用对称密钥加密传输""",
        "header_fields": [
            {"field": "请求行", "size": "可变", "desc": "格式：METHOD URL HTTP/Version，如 GET /index.html HTTP/1.1"},
            {"field": "Host", "size": "可变", "desc": "目标主机名，虚拟主机必需，如 www.example.com"},
            {"field": "User-Agent", "size": "可变", "desc": "客户端标识，如 Mozilla/5.0 (Windows NT 10.0)"},
            {"field": "Accept", "size": "可变", "desc": "客户端可接受的响应内容类型，如 text/html, application/json"},
            {"field": "Content-Type", "size": "可变", "desc": "请求/响应体的 MIME 类型，如 text/html; charset=utf-8"},
            {"field": "Content-Length", "size": "可变", "desc": "请求/响应体的字节长度"},
            {"field": "Cookie", "size": "可变", "desc": "客户端携带的 Cookie 数据，用于会话跟踪"},
            {"field": "Authorization", "size": "可变", "desc": "认证凭证，如 Bearer token 或 Basic base64(user:pass)"},
            {"field": "Connection", "size": "可变", "desc": "连接管理，keep-alive（保持）或 close（关闭）"},
        ],
        "example": """**请求示例：**
```
GET /api/users HTTP/1.1
Host: api.example.com
Accept: application/json
Authorization: Bearer eyJhbGciOiJIUzI1NiJ9...
Connection: keep-alive
```

**响应示例：**
```
HTTP/1.1 200 OK
Content-Type: application/json
Content-Length: 85
Set-Cookie: session=abc123; HttpOnly

{"users": [{"id": 1, "name": "张三"}, {"id": 2, "name": "李四"}]}
```

**常见状态码：**
- 200 OK — 请求成功
- 301 Moved Permanently — 永久重定向
- 404 Not Found — 资源不存在
- 500 Internal Server Error — 服务器内部错误""",
        "use_cases": [
            "Web 浏览：浏览器访问网页",
            "API 通信：前后端数据交互（RESTful API）",
            "文件下载：通过 URL 下载文件",
            "视频流：HLS/DASH 流媒体协议基于 HTTP",
        ],
        "related": ["TCP", "SSL/TLS", "DNS"],
        "tips": [
            "HTTP 是无状态的，状态管理靠 Cookie/Session/JWT",
            "HTTP/1.1 默认 keep-alive，HTTP/2 支持多路复用",
            "HTTPS 不是独立协议，而是 HTTP over TLS",
            "GET 请求参数在 URL 中，POST 参数在请求体中",
            "HTTP/3 基于 QUIC（UDP），不再使用 TCP",
        ],
    },

    "FTP": {
        "name": "FTP",
        "summary": "文件传输协议，用于在网络上进行文件传输",
        "what": """FTP（File Transfer Protocol）是用于在客户端和服务器之间传输文件的标准协议。它支持文件的上传、下载、删除、重命名等操作。

**关键特性：**
- 使用两个 TCP 连接：控制连接（端口21）和数据连接（端口20）
- 支持 ASCII 模式和二进制模式传输
- 支持匿名登录和账号密码认证
- 明文传输（不安全），FTPS 增加 SSL/TLS 加密""",
        "how": """**FTP 工作过程：**

1. **建立控制连接**：客户端连接服务器 21 端口
2. **身份认证**：发送 USER 和 PASS 命令
3. **发送命令**：通过控制连接发送命令（LIST、RETR、STOR 等）
4. **建立数据连接**：主动模式（服务器20端口连接客户端）或被动模式（客户端连接服务器随机端口）
5. **传输数据**：通过数据连接传输文件或目录列表
6. **关闭数据连接**：每次传输完成后关闭数据连接

**主动模式 vs 被动模式：**
- 主动模式（Active）：服务器从20端口主动连接客户端，可能被防火墙拦截
- 被动模式（PASV）：客户端主动连接服务器的随机端口，更安全""",
        "header_fields": [
            {"field": "USER", "size": "可变", "desc": "指定用户名，如 USER anonymous"},
            {"field": "PASS", "size": "可变", "desc": "指定密码，如 PASS guest@email.com"},
            {"field": "LIST", "size": "可变", "desc": "列出当前目录的文件和子目录"},
            {"field": "RETR", "size": "可变", "desc": "从服务器下载文件，如 RETR filename.txt"},
            {"field": "STOR", "size": "可变", "desc": "上传文件到服务器，如 STOR filename.txt"},
            {"field": "PWD", "size": "固定", "desc": "显示服务器当前工作目录"},
            {"field": "CWD", "size": "可变", "desc": "切换服务器目录"},
            {"field": "QUIT", "size": "固定", "desc": "断开与服务器的连接"},
        ],
        "example": """**FTP 会话示例：**
```
220 Welcome to FTP Server
USER admin
331 Password required for admin
PASS *****
230 User logged in
PWD
257 "/" is current directory
CWD /uploads
250 Directory changed to /uploads
STOR report.pdf
150 Opening data connection for report.pdf
226 Transfer complete
QUIT
221 Goodbye
```""",
        "use_cases": [
            "网站文件上传和管理",
            "大文件批量传输",
            "服务器备份和日志下载",
            "内部文件共享",
        ],
        "related": ["TCP", "SSH", "SFTP"],
        "tips": [
            "FTP 使用两个连接：控制连接（21）和数据连接（20）",
            "被动模式（PASV）更适合现代网络环境（防火墙友好）",
            "FTP 明文传输密码，建议使用 SFTP 或 FTPS",
            "匿名登录使用 anonymous 用户名",
        ],
    },

    "SMTP": {
        "name": "SMTP",
        "summary": "简单邮件传输协议，用于发送电子邮件",
        "what": """SMTP（Simple Mail Transfer Protocol）是用于发送电子邮件的标准协议。它定义了邮件服务器之间以及客户端与邮件服务器之间如何交换邮件。

**关键特性：**
- 基于 TCP，端口 25（服务器间）或 587（客户端提交）
- 文本协议，使用命令-响应模式
- 只负责发送邮件，不负责接收（接收用 POP3/IMAP）
- 明文传输，STARTTLS 可升级为加密连接""",
        "how": """**SMTP 发送邮件过程：**

1. **建立 TCP 连接**：客户端连接到 SMTP 服务器的 25 或 587 端口
2. **握手**：EHLO 命令标识发送方
3. **指定发件人**：MAIL FROM: <sender@example.com>
4. **指定收件人**：RCPT TO: <receiver@example.com>（可多个）
5. **发送邮件内容**：DATA 命令后发送邮件头和正文
6. **结束**：QUIT 命令断开连接

**邮件投递链路：**
发件人 → 发件方SMTP服务器 → (可能经过多个中继) → 收件方SMTP服务器 → 收件人（通过POP3/IMAP获取）""",
        "header_fields": [
            {"field": "EHLO/HELO", "size": "可变", "desc": "标识发送方主机名，如 EHLO mail.example.com"},
            {"field": "MAIL FROM", "size": "可变", "desc": "指定发件人地址"},
            {"field": "RCPT TO", "size": "可变", "desc": "指定收件人地址，可多次使用"},
            {"field": "DATA", "size": "固定", "desc": "开始传输邮件内容（邮件头+空行+正文）"},
            {"field": "QUIT", "size": "固定", "desc": "结束会话"},
            {"field": "STARTTLS", "size": "固定", "desc": "升级为 TLS 加密连接"},
        ],
        "example": """**SMTP 会话示例：**
```
220 mail.example.com ESMTP ready
EHLO client.local
250-mail.example.com Hello
250-STARTTLS
250 OK
MAIL FROM:<zhangsan@example.com>
250 Sender OK
RCPT TO:<lisi@example.com>
250 Recipient OK
DATA
354 End data with <CR><LF>.<CR><LF>
From: zhangsan@example.com
To: lisi@example.com
Subject: Meeting Tomorrow

Hi Li Si, let's meet at 3pm tomorrow.
.
250 Message accepted
QUIT
221 Bye
```""",
        "use_cases": [
            "发送电子邮件",
            "自动通知系统（告警、报告）",
            "邮件营销（批量发送）",
            "表单提交后发送确认邮件",
        ],
        "related": ["POP3", "IMAP", "TCP", "SSL/TLS"],
        "tips": [
            "SMTP 只负责发邮件，收邮件用 POP3 或 IMAP",
            "端口 25 用于服务器间通信，587 用于客户端提交",
            "SMTP 是推（Push）协议，POP3/IMAP 是拉（Pull）协议",
            "现代邮件系统还会用 SPF、DKIM、DMARC 防止垃圾邮件",
        ],
    },

    "DNS": {
        "name": "DNS",
        "summary": "域名系统，将域名解析为 IP 地址",
        "what": """DNS（Domain Name System）是互联网的核心基础设施，将人类可读的域名（如 www.example.com）转换为机器可识别的 IP 地址（如 93.184.216.34）。

**关键特性：**
- 分布式数据库，采用树状层级结构
- 使用 UDP 端口 53（查询），大数据时用 TCP 53
- 支持递归查询和迭代查询
- 结果可缓存，有 TTL（生存时间）机制""",
        "how": """**DNS 解析过程（以访问 www.example.com 为例）：**

1. **浏览器缓存**：先检查浏览器是否缓存了该域名的 IP
2. **操作系统缓存**：检查本地 hosts 文件和 DNS 缓存
3. **递归解析器**：向配置的 DNS 服务器（如 8.8.8.8）发起查询
4. **根域名服务器**：递归解析器向根服务器查询 .com 的权威服务器
5. **顶级域名服务器**：向 .com 服务器查询 example.com 的权威服务器
6. **权威域名服务器**：向 example.com 服务器查询 www 的 IP 地址
7. **返回结果**：IP 地址逐级返回，客户端缓存结果

**DNS 记录类型：**
- A：域名 → IPv4 地址
- AAAA：域名 → IPv6 地址
- CNAME：域名 → 另一个域名（别名）
- MX：域名 → 邮件服务器
- NS：域名 → 域名服务器
- TXT：文本记录（SPF、DKIM 等）""",
        "header_fields": [
            {"field": "Transaction ID", "size": "16bit", "desc": "事务标识符，用于匹配请求和响应"},
            {"field": "Flags", "size": "16bit", "desc": "标志位：QR(查询/响应)、OPCODE、AA(权威应答)、RD(期望递归)、RA(可用递归)"},
            {"field": "Questions", "size": "16bit", "desc": "问题数（通常为1）"},
            {"field": "Answers", "size": "16bit", "desc": "回答数"},
            {"field": "Authority", "size": "16bit", "desc": "权威记录数"},
            {"field": "Additional", "size": "16bit", "desc": "附加记录数"},
            {"field": "Query Name", "size": "可变", "desc": "查询的域名，如 www.example.com"},
            {"field": "Query Type", "size": "16bit", "desc": "查询类型：A(1)、AAAA(28)、CNAME(5)、MX(15) 等"},
        ],
        "example": """**DNS 查询示例（dig 命令）：**
```
$ dig www.example.com A

;; QUESTION SECTION:
;www.example.com.       IN  A

;; ANSWER SECTION:
www.example.com.    3600    IN  A    93.184.216.34

;; Query time: 23 msec
;; SERVER: 8.8.8.8#53
```

**常用公共 DNS：**
- Google: 8.8.8.8 / 8.8.4.4
- Cloudflare: 1.1.1.1
- 阿里: 223.5.5.5
- 腾讯: 119.29.29.29""",
        "use_cases": [
            "域名解析：浏览器访问网站",
            "邮件路由：MX 记录指定邮件服务器",
            "负载均衡：一个域名对应多个 IP",
            "CDN 加速：根据用户位置返回最近的服务器 IP",
        ],
        "related": ["UDP", "TCP", "HTTP"],
        "algorithms": [
            {
                "name": "递归 + 迭代混合解析算法",
                "type": "域名解析",
                "desc": "DNS 解析采用递归和迭代相结合的方式。客户端向本地 DNS 服务器发起递归查询（「你帮我查到底」），而本地 DNS 服务器向各级 DNS 服务器发起迭代查询（「你告诉我下一步该问谁」）。这种设计减轻了根服务器的负担。",
                "steps": [
                    "1. 客户端检查浏览器缓存 → 操作系统缓存 → hosts 文件",
                    "2. 向本地 DNS 服务器（如 8.8.8.8）发起递归查询",
                    "3. 本地 DNS 检查自己的缓存，如果有则直接返回",
                    "4. 缓存未命中，向根 DNS 服务器（13组根服务器）迭代查询",
                    "5. 根服务器返回：「我不知道 www.example.com，但 .com 的权威服务器是这些」",
                    "6. 本地 DNS 向 .com 顶级域名服务器迭代查询",
                    "7. .com 服务器返回：「我不知道 www.example.com，但 example.com 的权威服务器是这些」",
                    "8. 本地 DNS 向 example.com 权威服务器迭代查询",
                    "9. 权威服务器返回：「www.example.com 的 IP 是 93.184.216.34」",
                    "10. 本地 DNS 将结果缓存（根据 TTL），返回给客户端",
                ],
                "example": """解析 www.example.com 的完整过程:

客户端 → 本地DNS(8.8.8.8): www.example.com 的 IP 是什么？（递归）
本地DNS → 根DNS(.): www.example.com 的 IP？（迭代）
根DNS → 本地DNS: 我不知道，但 .com 的 DNS 是 a.gtld-servers.net
本地DNS → .com DNS: www.example.com 的 IP？（迭代）
.com DNS → 本地DNS: 我不知道，但 example.com 的 DNS 是 ns1.example.com
本地DNS → example.com 权威DNS: www.example.com 的 IP？（迭代）
权威DNS → 本地DNS: 93.184.216.34，TTL=3600
本地DNS → 客户端: 93.184.216.34（递归应答）

缓存层级:
浏览器缓存 (几分钟)
操作系统缓存 (受 TTL 控制)
本地DNS缓存 (受 TTL 控制)
→ 第二次访问同一域名，直接从缓存返回，无需查询""",
            },
        ],
        "tips": [
            "DNS 查询通常用 UDP，区域传输（AXFR）用 TCP",
            "递归查询：客户端只问一次，DNS 服务器负责查到底",
            "迭代查询：DNS 服务器每次返回下一步该问谁",
            "TTL 决定缓存时间，TTL 越短更新越快但查询越多",
            "DNS 也有安全扩展：DNSSEC 防止 DNS 劫持",
            "13 组根服务器用任播技术在全球部署了上千个节点",
        ],
    },

    "SSH": {
        "name": "SSH",
        "summary": "安全外壳协议，加密的远程登录和命令执行",
        "what": """SSH（Secure Shell）是一种加密的网络协议，用于在不安全的网络上安全地远程登录、执行命令和传输文件。它是 Telnet 的安全替代品。

**关键特性：**
- 默认端口 22
- 所有数据（包括密码）都经过加密传输
- 支持公钥认证和密码认证
- 支持端口转发和隧道（SSH Tunnel）
- 可用于安全文件传输（SCP/SFTP）""",
        "how": """**SSH 连接建立过程：**

1. **TCP 握手**：客户端连接服务器 22 端口
2. **版本协商**：双方交换 SSH 协议版本
3. **密钥交换**：使用 Diffie-Hellman 算法协商会话密钥
4. **服务器认证**：服务器发送主机密钥，客户端验证（首次连接会提示信任）
5. **用户认证**：密码认证或公钥认证
6. **建立加密通道**：后续所有数据通过对称加密传输
7. **打开会话**：请求 shell 或执行命令""",
        "header_fields": [
            {"field": "Packet Length", "size": "4字节", "desc": "包长度（不含 MAC 和长度字段本身）"},
            {"field": "Padding Length", "size": "1字节", "desc": "填充长度"},
            {"field": "Message Code", "size": "1字节", "desc": "消息类型：1(Disconnect)、2(Ignore)、5(ServiceRequest) 等"},
            {"field": "Payload", "size": "可变", "desc": "实际数据（加密后的）"},
            {"field": "MAC", "size": "可变", "desc": "消息认证码，用于验证数据完整性"},
        ],
        "example": """**SSH 登录示例：**
```bash
# 密码登录
ssh admin@192.168.1.100

# 指定端口
ssh -p 2222 admin@192.168.1.100

# 公钥登录
ssh -i ~/.ssh/id_rsa admin@192.168.1.100

# 执行远程命令
ssh admin@192.168.1.100 "df -h"

# 安全文件传输
scp local.txt admin@192.168.1.100:/path/
sftp admin@192.168.1.100

# SSH 端口转发（本地转发）
ssh -L 8080:internal:80 admin@jump-server
```""",
        "use_cases": [
            "远程服务器管理（Linux/Unix）",
            "安全文件传输（SCP/SFTP）",
            "Git 仓库操作（SSH 协议）",
            "端口转发和 SSH 隧道",
            "跳板机/堡垒机访问",
        ],
        "related": ["Telnet", "SCP", "TCP"],
        "tips": [
            "SSH 是 Telnet 的安全替代品，所有数据加密",
            "首次连接会提示保存服务器指纹（known_hosts）",
            "公钥认证比密码认证更安全，推荐使用",
            "SSH 隧道可以安全地访问内网服务",
            "默认端口 22 建议修改为非标准端口以提高安全性",
        ],
    },

    "Telnet": {
        "name": "Telnet",
        "summary": "远程终端协议，明文传输（已被 SSH 取代）",
        "what": """Telnet（Telecommunication Network）是最早的远程终端协议，诞生于 1969 年，允许用户通过网络登录到远程计算机并执行命令。由于所有数据（包括密码）都以明文传输，在现代网络中已被 SSH 完全取代。

**形象理解：**
Telnet 就像用对讲机和远程电脑对话——你说的每一个字（包括密码）都通过对讲机广播出去，任何人都能听到。SSH 则像是用加密电话——只有你和对方能听到内容。

**关键特性：**
- 默认端口 23，基于 TCP
- 所有数据明文传输（包括用户名和密码）——极不安全
- 逐字符传输（你每按一个键，就立即发送到服务器）
- 使用 NVT（网络虚拟终端）屏蔽不同终端的差异
- 现代主要用途：手动测试 TCP 端口和服务

**为什么 Telnet 被淘汰：**
- 密码明文传输，容易被嗅探
- 没有数据加密，所有操作可被中间人看到
- 没有服务器身份验证，容易被中间人攻击
- SSH 提供了加密、认证、完整性保护，全面替代 Telnet""",
        "how": """**Telnet 工作过程：**

1. **建立 TCP 连接**：客户端连接服务器 23 端口
2. **选项协商**：双方通过 IAC 命令协商终端参数
   - WILL/WONT：我愿意/不愿意使用某选项
   - DO/DONT：请你/请不要使用某选项
   - 常见选项：回显(ECHO)、终端类型(TERMINAL TYPE)、窗口大小(NAWS)
3. **NVT 传输**：使用网络虚拟终端格式传输数据
   - 客户端键盘输入 → NVT → 服务器
   - 服务器输出 → NVT → 客户端屏幕
4. **认证**：服务器提示输入用户名和密码（明文传输！）
5. **Shell 会话**：认证成功后，服务器分配 shell，用户输入命令
6. **断开连接**：输入 exit 或关闭连接

**NVT（网络虚拟终端）：**
NVT 是一种虚拟的通用终端，使用 ASCII 字符集。Telnet 将不同终端的差异屏蔽在 NVT 之后，使得异构系统之间也能通信。""",
        "header_fields": [
            {"field": "IAC (Interpret As Command)", "size": "1字节", "desc": "值 0xFF，表示后续字节是 Telnet 命令而非数据"},
            {"field": "Command", "size": "1字节", "desc": "命令类型：SE(240)子选项结束、NOP(241)空操作、WILL(251)/WONT(252)选项协商、DO(253)/DONT(254)"},
            {"field": "Option Code", "size": "1字节", "desc": "选项代码：ECHO(1)、SUPPRESS GO AHEAD(3)、TERMINAL TYPE(24)、NAWS(31)"},
        ],
        "example": """**Telnet 的两种典型用途：**

**用途1：手动测试 HTTP 服务（调试 Web 服务器）：**
```
$ telnet www.example.com 80
Trying 93.184.216.34...
Connected to www.example.com.
Escape character is '^]'.

GET / HTTP/1.1          ← 手动输入 HTTP 请求
Host: www.example.com   ← 注意：Host 头是 HTTP/1.1 必需的
                         ← 空行表示请求结束

HTTP/1.1 200 OK         ← 服务器的响应
Content-Type: text/html
Content-Length: 1256
...
```

**用途2：手动测试 SMTP 服务（调试邮件服务器）：**
```
$ telnet mail.example.com 25
220 mail.example.com ESMTP Postfix
EHLO client.local
250-mail.example.com
250-STARTTLS
250 OK
MAIL FROM:<test@example.com>
250 2.1.0 Ok
RCPT TO:<user@example.com>
250 2.1.5 Ok
DATA
354 End data with <CR><LF>.<CR><LF>
Subject: Test Email

This is a test.
.
250 2.0.0 Ok: queued
QUIT
221 2.0.0 Bye
```

**用途3：测试端口是否开放：**
```bash
# 如果能连接，说明端口开放
telnet 192.168.1.1 22    # SSH 端口
telnet 192.168.1.1 3306  # MySQL 端口
telnet 192.168.1.1 6379  # Redis 端口

# 如果连接被拒绝，说明端口未开放或被防火墙阻止
```""",
        "use_cases": [
            "手动测试 TCP 端口是否开放（最常用用途）",
            "手动调试 HTTP、SMTP、POP3 等文本协议",
            "排查网络连接问题（确认服务器是否响应）",
            "老旧设备的远程管理（不推荐，应改用 SSH）",
            "学习协议交互过程（手动发送命令观察响应）",
        ],
        "related": ["SSH", "TCP"],
        "tips": [
            "Telnet 明文传输密码，生产环境务必使用 SSH",
            "现代用途主要是端口测试：telnet host port，能连上说明端口开放",
            "Windows 10/11 默认不安装 Telnet 客户端，需在「启用或关闭 Windows 功能」中手动开启",
            "替代工具：nc (netcat) 功能更强大，nmap 可以批量扫描端口",
            "Telnet 的转义字符 Ctrl+] 可以进入 telnet 命令模式",
            "如果只是测试端口，curl -v host:port 或 nc -zv host port 更方便",
        ],
    },

    "SNMP": {
        "name": "SNMP",
        "summary": "简单网络管理协议，网络设备监控和管理",
        "what": """SNMP（Simple Network Management Protocol）是用于管理和监控网络设备（路由器、交换机、服务器、打印机等）的标准协议。

**关键特性：**
- 默认端口 161（查询）、162（Trap 告警）
- 基于 UDP
- 使用 MIB（管理信息库）定义可管理的对象
- 支持 GET（查询）、SET（设置）、TRAP（告警）操作""",
        "how": """**SNMP 工作模型：**

1. **管理站（Manager）**：运行 SNMP 管理软件，发起查询
2. **代理（Agent）**：运行在被管理设备上，响应查询
3. **MIB（管理信息库）**：树状结构的数据库，定义设备可管理的参数
4. **OID（对象标识符）**：MIB 中每个参数的唯一标识，如 1.3.6.1.2.1.1.1（系统描述）

**SNMP 操作：**
- GET：管理站查询代理的某个 OID 值
- GETNEXT：遍历 MIB 树
- SET：修改代理的某个配置值
- TRAP：代理主动向管理站发送告警""",
        "header_fields": [
            {"field": "Version", "size": "可变", "desc": "SNMP 版本：1(v1)、2(v2c)、3(v3)"},
            {"field": "Community", "size": "可变", "desc": "团体名（v1/v2c 的认证方式），如 public（只读）、private（读写）"},
            {"field": "PDU Type", "size": "可变", "desc": "操作类型：GetRequest(0)、GetNextRequest(1)、SetRequest(3)、Trap(4)"},
            {"field": "Request ID", "size": "4字节", "desc": "请求标识，用于匹配请求和响应"},
            {"field": "OID", "size": "可变", "desc": "对象标识符，如 1.3.6.1.2.1.1.3.0（系统运行时间）"},
            {"field": "Value", "size": "可变", "desc": "OID 对应的值"},
        ],
        "example": """**使用 snmpwalk 查询设备信息：**
```bash
# 查询系统描述
snmpwalk -v2c -c public 192.168.1.1 1.3.6.1.2.1.1.1
# 输出: SNMPv2-MIB::sysDescr.0 = STRING: Cisco IOS

# 查询接口流量
snmpwalk -v2c -c public 192.168.1.1 1.3.6.1.2.1.2.2.1.10
# 输出: IF-MIB::ifInOctets.1 = Counter32: 123456789

# 常用 OID
# 1.3.6.1.2.1.1.1 — 系统描述
# 1.3.6.1.2.1.1.3 — 系统运行时间
# 1.3.6.1.2.1.1.5 — 系统名称
```""",
        "use_cases": [
            "网络设备监控（路由器、交换机）",
            "服务器性能监控（CPU、内存、磁盘）",
            "网络流量监控",
            "设备故障告警（Trap）",
        ],
        "related": ["UDP", "TCP"],
        "tips": [
            "v1/v2c 使用明文团体名，v3 支持加密和用户认证",
            "public 是默认只读团体名，private 是读写，应修改",
            "OID 是树状结构，从根节点 1 开始逐级编号",
            "SNMP Trap 是设备主动推送告警，不需要轮询",
        ],
    },

    "DHCP": {
        "name": "DHCP",
        "summary": "动态主机配置协议，自动分配 IP 地址",
        "what": """DHCP（Dynamic Host Configuration Protocol）用于自动为网络中的设备分配 IP 地址、子网掩码、网关、DNS 服务器等网络配置参数。

**关键特性：**
- 服务器端口 67，客户端端口 68
- 基于 UDP（因为客户端还没有 IP 地址）
- 使用广播方式发现 DHCP 服务器
- 支持 IP 地址租约（Lease）机制""",
        "how": """**DHCP 四步过程（DORA）：**

1. **Discover（发现）**：客户端广播 DHCP Discover 消息（源 0.0.0.0:68，目的 255.255.255.255:67）
2. **Offer（提供）**：DHCP 服务器回复 DHCP Offer，提供可用 IP 地址
3. **Request（请求）**：客户端选择一个 Offer，广播 DHCP Request 确认
4. **ACK（确认）**：服务器发送 DHCP ACK，确认分配并提供租约信息

**租约续期：**
- 租期过半时，客户端尝试续租
- 租期 87.5% 时，如果续租失败，尝试联系其他 DHCP 服务器""",
        "header_fields": [
            {"field": "Op", "size": "1字节", "desc": "操作码：1=请求，2=响应"},
            {"field": "HType", "size": "1字节", "desc": "硬件类型：1=以太网"},
            {"field": "HLen", "size": "1字节", "desc": "硬件地址长度：6（MAC 地址）"},
            {"field": "XID", "size": "4字节", "desc": "事务 ID，用于匹配请求和响应"},
            {"field": "CIAddr", "size": "4字节", "desc": "客户端当前 IP 地址（如果有的话）"},
            {"field": "YIAddr", "size": "4字节", "desc": "服务器分配给客户端的 IP 地址"},
            {"field": "SIAddr", "size": "4字节", "desc": "DHCP 服务器的 IP 地址"},
            {"field": "CHAddr", "size": "16字节", "desc": "客户端硬件地址（MAC 地址）"},
        ],
        "example": """**DHCP 交互过程（抓包视角）：**
```
1. Client → Broadcast: DHCP Discover
   "我需要一个 IP 地址！"
   MAC: AA:BB:CC:DD:EE:FF

2. Server → Client: DHCP Offer
   "我可以给你 192.168.1.100"
   租约时间: 24小时
   网关: 192.168.1.1
   DNS: 8.8.8.8

3. Client → Broadcast: DHCP Request
   "好的，我要 192.168.1.100"

4. Server → Client: DHCP ACK
   "确认！IP 归你了"
```""",
        "use_cases": [
            "自动分配 IP 地址给局域网设备",
            "自动配置网关、DNS、子网掩码",
            "大型网络的 IP 地址管理",
            "WiFi 热点自动分配网络参数",
        ],
        "related": ["UDP", "ARP"],
        "algorithms": [
            {
                "name": "DORA 四步分配算法",
                "type": "地址分配",
                "desc": "DHCP 的核心地址分配过程，通过 Discover → Offer → Request → ACK 四个步骤，让客户端在没有 IP 地址的情况下，通过广播方式获取完整的网络配置。整个过程中客户端使用 0.0.0.0 作为源 IP（因为还没有 IP），使用广播地址 255.255.255.255 作为目的 IP。",
                "steps": [
                    "1. Discover（广播）：客户端广播「我需要 IP」，包含自己的 MAC 地址",
                    "2. Offer（单播/广播）：DHCP 服务器回复「我可以给你 192.168.1.100」，包含 IP、子网掩码、网关、DNS、租约时间",
                    "3. Request（广播）：客户端选择一个 Offer 并广播「我要 192.168.1.100」（广播是为了通知其他 DHCP 服务器「我选了别人」）",
                    "4. ACK（单播/广播）：服务器确认「IP 归你了，租约 24 小时」",
                ],
                "example": """完整 DORA 过程（抓包视角）:

1. Client (MAC=AA:BB:CC:DD:EE:FF) → Broadcast
   DHCP Discover
   源IP: 0.0.0.0:68  目的IP: 255.255.255.255:67
   "我需要一个IP地址！"

2. Server (192.168.1.1) → Client
   DHCP Offer
   提供IP: 192.168.1.100
   子网掩码: 255.255.255.0
   网关: 192.168.1.1
   DNS: 8.8.8.8
   租约: 24小时

3. Client → Broadcast
   DHCP Request
   "好的，我要 192.168.1.100"

4. Server → Client
   DHCP ACK
   "确认！192.168.1.100 归你了"

租约续期:
- 50% 租期(T1): 客户端尝试向原服务器续租
- 87.5% 租期(T2): 如果T1失败，尝试联系任何DHCP服务器
- 100% 租期: 如果都失败，释放IP，重新DORA""",
            },
        ],
        "tips": [
            "DHCP 使用广播，不能跨越路由器（除非配置 DHCP Relay）",
            "DORA 四步：Discover → Offer → Request → ACK",
            "客户端没有 IP 时使用 0.0.0.0 作为源地址",
            "DHCP 可以分配 IP、子网掩码、网关、DNS、NTP 等参数",
            "IP 地址有租约时间，到期需要续租",
            "Request 使用广播是为了通知其他 DHCP 服务器「我选了别人」",
        ],
    },

    # ══════════════════════════════════════════════════════════════
    #  PRESENTATION LAYER (OSI 6)
    # ══════════════════════════════════════════════════════════════

    "SSL/TLS": {
        "name": "SSL/TLS",
        "summary": "安全套接层/传输层安全，提供加密通信",
        "what": """SSL（Secure Sockets Layer）/ TLS（Transport Layer Security）是为网络通信提供安全性的加密协议。TLS 是 SSL 的继任者，目前主流版本是 TLS 1.2 和 TLS 1.3。

**关键特性：**
- 工作在传输层之上（表示层/会话层）
- 提供数据加密、身份验证、数据完整性三大保障
- HTTPS = HTTP + TLS
- TLS 1.3 握手只需 1-RTT（TLS 1.2 需要 2-RTT）""",
        "how": """**TLS 1.2 握手过程（2-RTT）：**

1. **Client Hello**：客户端发送支持的 TLS 版本、加密套件列表、随机数
2. **Server Hello**：服务器选择加密套件，发送随机数和数字证书
3. **证书验证**：客户端验证服务器证书的合法性（CA 签名链）
4. **密钥交换**：使用 ECDHE 算法交换预主密钥
5. **生成会话密钥**：双方使用随机数和预主密钥生成对称密钥
6. **完成握手**：双方发送 Finished 消息，确认加密通道建立

**TLS 1.3 简化握手（1-RTT）：**
- 客户端在 Client Hello 中就发送密钥共享
- 服务器在 Server Hello 中完成密钥交换
- 减少了一轮往返""",
        "header_fields": [
            {"field": "ContentType", "size": "1字节", "desc": "内容类型：20(ChangeCipherSpec)、21(Alert)、22(Handshake)、23(Application)"},
            {"field": "Version", "size": "2字节", "desc": "TLS 版本：0x0301(TLS1.0)、0x0303(TLS1.2)、0x0304(TLS1.3)"},
            {"field": "Length", "size": "2字节", "desc": "载荷长度"},
            {"field": "HandshakeType", "size": "1字节", "desc": "握手类型：1(ClientHello)、2(ServerHello)、11(Certificate)、16(ClientKeyExchange)"},
            {"field": "CipherSuite", "size": "2字节", "desc": "加密套件，如 TLS_AES_256_GCM_SHA384"},
        ],
        "example": """**TLS 握手抓包（Wireshark）：**
```
Client Hello:
  Version: TLS 1.2
  Random: 0x1a2b3c4d...
  Cipher Suites: [TLS_AES_128_GCM_SHA256, TLS_AES_256_GCM_SHA384, ...]
  Server Name: www.example.com (SNI)

Server Hello:
  Version: TLS 1.2
  Cipher Suite: TLS_AES_256_GCM_SHA384
  Certificate: [X.509 cert chain]

[Application Data] (加密后的 HTTP 请求/响应)
```""",
        "use_cases": [
            "HTTPS 安全网页浏览",
            "安全邮件传输（SMTPS、IMAPS）",
            "VPN 连接",
            "安全文件传输（FTPS）",
            "API 安全通信",
        ],
        "related": ["HTTP", "TCP", "HTTPS"],
        "algorithms": [
            {
                "name": "Diffie-Hellman 密钥交换（DHE/ECDHE）",
                "type": "密钥协商",
                "desc": "TLS 握手阶段的核心算法，让双方在不安全的信道上协商出一个共享的对称密钥，而不需要事先共享任何秘密。即使攻击者截获了所有通信内容，也无法推算出最终的密钥。ECDHE（椭圆曲线 DH）是现代 TLS 的首选。",
                "steps": [
                    "双方协商椭圆曲线参数（如 P-256）和基点 G",
                    "客户端生成随机私钥 a，计算公钥 A = a × G，发送给服务器",
                    "服务器生成随机私钥 b，计算公钥 B = b × G，发送给客户端",
                    "客户端计算共享密钥 S = a × B = a × b × G",
                    "服务器计算共享密钥 S = b × A = b × a × G",
                    "双方得到相同的 S，但攻击者只知道 A 和 B，无法推算 S（离散对数难题）",
                    "S 经过 KDF（密钥派生函数）生成实际的对称加密密钥",
                ],
                "example": """简化示例（小数字，实际使用256位以上的大数）:
公开参数: 素数 p=23, 基数 g=5

客户端:                          服务器:
选私钥 a=6                       选私钥 b=15
计算 A = 5^6 mod 23 = 8          计算 B = 5^15 mod 23 = 19
发送 A=8 ──────────────────────→
←────────────────────────────── 发送 B=19
计算 S = 19^6 mod 23 = 2         计算 S = 8^15 mod 23 = 2
共享密钥 = 2 ✓                   共享密钥 = 2 ✓

攻击者只知道: p=23, g=5, A=8, B=19
无法计算 a=6 或 b=15（离散对数难题）""",
            },
            {
                "name": "RSA 密钥交换（已弃用）",
                "type": "密钥协商",
                "desc": "TLS 1.2 及更早版本支持的密钥交换方式。客户端生成预主密钥（Pre-Master Secret），用服务器的 RSA 公钥加密后发送。服务器用私钥解密得到预主密钥。缺点是不支持前向保密——如果服务器私钥泄露，所有历史会话都可被解密。TLS 1.3 已移除 RSA 密钥交换。",
                "steps": [
                    "服务器将其 RSA 公钥包含在数字证书中发送给客户端",
                    "客户端验证证书合法性（CA 签名链）",
                    "客户端生成 48 字节的预主密钥（Pre-Master Secret）",
                    "客户端用服务器的 RSA 公钥加密预主密钥，发送给服务器",
                    "服务器用 RSA 私钥解密，得到预主密钥",
                    "双方用预主密钥 + 客户端随机数 + 服务器随机数生成主密钥",
                    "主密钥派生出会话密钥（加密密钥 + MAC 密钥 + IV）",
                ],
                "example": """RSA 密钥交换过程:
Client → Server: ClientHello (支持的加密套件, 随机数)
Server → Client: ServerHello + Certificate (RSA公钥)
Client: 验证证书, 生成 PreMasterSecret
Client → Server: {PreMasterSecret}_RSA_PublicKey (加密)
Server: RSA_PrivateKey 解密得到 PreMasterSecret
双方: MasterSecret = PRF(PreMasterSecret, ClientRandom, ServerRandom)
     会话密钥 = PRF(MasterSecret, ...)

问题: 如果攻击者录了流量，将来服务器私钥泄露，可以解密 PreMasterSecret""",
            },
        ],
        "tips": [
            "SSL 已被淘汰，现在应该说 TLS（但习惯上仍叫 SSL/TLS）",
            "TLS 1.3 是最新版本，更安全更快速",
            "证书验证依赖 CA（证书颁发机构）的信任链",
            "SNI（Server Name Indication）允许一个 IP 托管多个 HTTPS 站点",
            "TLS 可以在任何 TCP 连接上使用，不仅限于 HTTP",
            "ECDHE 支持前向保密（PFS），即使私钥泄露也不影响历史会话",
            "TLS 1.3 强制使用 ECDHE，移除了 RSA 密钥交换",
        ],
    },

    "MIME": {
        "name": "MIME",
        "summary": "多用途互联网邮件扩展，定义邮件和 Web 内容类型",
        "what": """MIME（Multipurpose Internet Mail Extensions）是一种标准，用于标识文件的类型和格式。最初用于邮件附件，现在广泛用于 HTTP 的 Content-Type。

**关键特性：**
- 使用 type/subtype 格式标识内容类型
- 支持邮件附件（原始 SMTP 只支持 ASCII 文本）
- HTTP 协议用 MIME 类型标识请求/响应体格式""",
        "how": """**MIME 类型体系：**

**主类型（type）：**
- text：纯文本（text/html, text/css, text/plain）
- image：图片（image/png, image/jpeg, image/gif）
- audio：音频（audio/mpeg, audio/ogg）
- video：视频（video/mp4, video/webm）
- application：应用程序数据（application/json, application/pdf, application/zip）
- multipart：多部分混合体（multipart/form-data, multipart/byteranges）

**邮件中的 MIME 使用：**
邮件头声明 MIME 版本和各部分的 Content-Type，支持在一个邮件中包含文本、HTML、附件等多部分内容。""",
        "header_fields": [
            {"field": "MIME-Version", "size": "可变", "desc": "MIME 版本，通常为 1.0"},
            {"field": "Content-Type", "size": "可变", "desc": "内容类型，如 text/html; charset=utf-8"},
            {"field": "Content-Transfer-Encoding", "size": "可变", "desc": "编码方式：7bit、base64、quoted-printable"},
            {"field": "Content-Disposition", "size": "可变", "desc": "内容处理方式：inline（内联显示）或 attachment（附件下载）"},
        ],
        "example": """**HTTP 中的 MIME 使用：**
```
Content-Type: application/json; charset=utf-8
Content-Type: image/png
Content-Type: multipart/form-data; boundary=----abc123
```

**邮件中的 MIME 使用：**
```
MIME-Version: 1.0
Content-Type: multipart/mixed; boundary="boundary123"

--boundary123
Content-Type: text/plain; charset=utf-8

这是邮件正文

--boundary123
Content-Type: application/pdf
Content-Disposition: attachment; filename="report.pdf"
Content-Transfer-Encoding: base64

JVBERi0xLjQK...
--boundary123--
```""",
        "use_cases": [
            "HTTP Content-Type 标识请求/响应格式",
            "邮件附件传输",
            "文件上传（multipart/form-data）",
            "浏览器根据 MIME 类型决定如何处理内容",
        ],
        "related": ["HTTP", "SMTP"],
        "tips": [
            "HTTP 的 Content-Type 就是 MIME 类型",
            "常见的 application/json、text/html 都是 MIME 类型",
            "邮件附件用 base64 编码后嵌入 MIME 多部分消息中",
            "浏览器根据 MIME 类型决定是显示还是下载",
        ],
    },

    # ══════════════════════════════════════════════════════════════
    #  SESSION LAYER (OSI 5)
    # ══════════════════════════════════════════════════════════════

    "NetBIOS": {
        "name": "NetBIOS",
        "summary": "网络基本输入输出系统，局域网通信",
        "what": """NetBIOS（Network Basic Input/Output System）是 IBM 开发的局域网通信协议，提供名称服务、数据报服务和会话服务。主要用于 Windows 局域网文件和打印机共享。

**关键特性：**
- 端口 137（名称服务）、138（数据报）、139（会话）
- 提供最多 16 个字符的计算机名称解析
- 在现代网络中已被 DNS 和 SMB over TCP 取代""",
        "how": """**NetBIOS 三种服务：**

1. **名称服务（Name Service，端口137）**：注册和解析 NetBIOS 名称，类似局域网内的 DNS
2. **数据报服务（Datagram Service，端口138）**：无连接的消息传递，类似 UDP
3. **会话服务（Session Service，端口139）**：面向连接的可靠通信，类似 TCP

**名称解析过程：**
1. 广播查询：在局域网内广播 NetBIOS 名称查询
2. WINS 查询：向 WINS 服务器查询（如果配置了的话）
3. DNS 查询：fallback 到 DNS 查询""",
        "header_fields": [
            {"field": "Name", "size": "16字节", "desc": "NetBIOS 名称（15字符 + 类型后缀）"},
            {"field": "Type", "size": "1字节", "desc": "名称类型：0x00(工作站)、0x20(文件服务器)、0x1D(主浏览器)"},
            {"field": "Flags", "size": "2字节", "desc": "标志位：组名/唯一名、注册/释放/查询"},
            {"field": "TTL", "size": "4字节", "desc": "名称记录的生存时间（秒）"},
        ],
        "example": """**NetBIOS 名称查询：**
```
查询: WORKGROUP\\\\FILESERVER
类型: 0x20 (File Server)
结果: 192.168.1.50

net use \\\\\\\\192.168.1.50\\\\share /user:admin
```""",
        "use_cases": [
            "Windows 局域网文件共享",
            "网络邻居浏览",
            "旧版 Windows 网络通信",
        ],
        "related": ["TCP", "UDP", "DNS"],
        "tips": [
            "NetBIOS 名称最多 15 个字符，第 16 字节是类型标识",
            "现代 Windows 使用 SMB over TCP（端口 445）替代 NetBIOS",
            "禁用 NetBIOS 可以提高安全性",
        ],
    },

    "RPC": {
        "name": "RPC",
        "summary": "远程过程调用，允许程序调用远程服务器上的过程",
        "what": """RPC（Remote Procedure Call）是一种协议，允许程序调用远程服务器上的函数/过程，就像调用本地函数一样。底层网络通信对程序员透明。

**关键特性：**
- 端口 111（portmapper）
- 屏蔽网络通信细节，简化分布式编程
- ONC RPC（Sun RPC）和 Microsoft RPC 是两种主要实现""",
        "how": """**RPC 调用过程：**

1. **客户端存根（Client Stub）**：将函数参数序列化（Marshalling）
2. **发送请求**：通过网络发送到服务器
3. **服务器存根（Server Stub）**：反序列化参数（Unmarshalling）
4. **执行函数**：调用实际的服务器端函数
5. **返回结果**：将返回值序列化后发回客户端
6. **客户端接收**：反序列化返回值，返回给调用者""",
        "header_fields": [
            {"field": "Program Number", "size": "4字节", "desc": "RPC 程序编号（如 NFS=100003）"},
            {"field": "Version", "size": "4字节", "desc": "程序版本号"},
            {"field": "Procedure", "size": "4字节", "desc": "过程/函数编号"},
            {"field": "Credentials", "size": "可变", "desc": "认证信息（AUTH_NONE、AUTH_SYS、AUTH_KERB）"},
        ],
        "example": """**NFS（基于 RPC）的使用：**
```bash
# NFS 使用 RPC 实现远程文件系统访问
mount -t nfs server:/share /mnt/nfs

# 查看 RPC 服务
rpcinfo -p server
```""",
        "use_cases": [
            "NFS 网络文件系统",
            "NIS 网络信息服务",
            "分布式计算框架",
            "微服务间通信（gRPC 是现代 RPC 框架）",
        ],
        "related": ["TCP", "UDP"],
        "tips": [
            "gRPC 是 Google 的现代 RPC 框架，基于 HTTP/2 和 Protocol Buffers",
            "RPC 使用 portmapper（端口111）来动态查找服务端口",
            "RPC 可以基于 TCP 或 UDP 传输",
        ],
    },

    "PPTP": {
        "name": "PPTP",
        "summary": "点对点隧道协议，VPN 技术",
        "what": """PPTP（Point-to-Point Tunneling Protocol）是微软开发的 VPN 协议，在公网上创建加密隧道，实现远程安全访问企业网络。

**关键特性：**
- 端口 1723（控制连接）
- 使用 GRE（协议号47）封装数据
- 配置简单，兼容性好
- 安全性较弱（已被 L2TP/IPSec 和 OpenVPN 取代）""",
        "how": """**PPTP 工作过程：**

1. **建立控制连接**：客户端连接服务器 1723 端口
2. **PPP 协商**：进行 LCP（链路控制协议）协商
3. **认证**：使用 MS-CHAPv2 或 EAP 进行身份验证
4. **建立 GRE 隧道**：创建 GRE 隧道封装 PPP 数据
5. **数据传输**：PPP 帧封装在 GRE 包中通过隧道传输""",
        "header_fields": [
            {"field": "MessageType", "size": "2字节", "desc": "消息类型：1(StartSessionRequest)、2(StartSessionReply)"},
            {"field": "Cookie", "size": "4字节", "desc": "会话 Cookie（Magic Cookie）"},
            {"field": "CallID", "size": "2字节", "desc": "调用标识符"},
        ],
        "example": """**Windows PPTP VPN 配置：**
```
VPN 类型: PPTP
服务器: vpn.company.com
用户名: employee
密码: ********
```""",
        "use_cases": [
            "远程访问企业内网",
            "跨地域网络互联",
        ],
        "related": ["L2TP", "TCP", "GRE"],
        "tips": [
            "PPTP 安全性较弱，不建议用于安全要求高的场景",
            "推荐使用 L2TP/IPSec 或 WireGuard 替代",
            "PPTP 使用 GRE 协议，防火墙需要放行协议号47",
        ],
    },

    "L2TP": {
        "name": "L2TP",
        "summary": "第二层隧道协议，VPN 隧道",
        "what": """L2TP（Layer 2 Tunneling Protocol）结合了 PPTP 和 L2F 的优点，通常与 IPSec 配合使用，提供安全的 VPN 连接。

**关键特性：**
- 端口 1701
- 本身不提供加密，需要与 IPSec 配合
- 支持多协议封装
- 比 PPTP 更安全、更灵活""",
        "how": """**L2TP/IPSec 工作过程：**

1. **IKE Phase 1**：建立 ISAKMP SA（安全关联）
2. **IKE Phase 2**：建立 IPSec SA，用于保护 L2TP 流量
3. **L2TP 隧道建立**：通过 IPSec 加密通道建立 L2TP 隧道
4. **PPP 会话**：在 L2TP 隧道内建立 PPP 会话
5. **数据传输**：PPP 帧封装在 L2TP 中，再用 IPSec 加密""",
        "header_fields": [
            {"field": "TunnelID", "size": "2字节", "desc": "隧道标识符"},
            {"field": "SessionID", "size": "2字节", "desc": "会话标识符"},
            {"field": "Ns", "size": "2字节", "desc": "发送序列号"},
            {"field": "Nr", "size": "2字节", "desc": "接收序列号"},
        ],
        "example": """**L2TP/IPSec VPN 配置：**
```
VPN 类型: L2TP/IPSec with PSK
服务器: vpn.company.com
预共享密钥: MySecretKey123
用户名: employee
密码: ********
```""",
        "use_cases": [
            "企业 VPN 远程访问",
            "ISP 提供的 VPN 服务",
            "站点间 VPN 连接",
        ],
        "related": ["PPTP", "IPSec", "UDP"],
        "tips": [
            "L2TP 本身不加密，必须与 IPSec 配合使用",
            "L2TP/IPSec 使用 UDP 端口 1701、500（IKE）、4500（NAT-T）",
            "比 PPTP 更安全，但配置更复杂",
        ],
    },

    "SCP": {
        "name": "SCP",
        "summary": "安全复制协议，基于 SSH 的加密文件传输",
        "what": """SCP（Secure Copy Protocol）是一种基于 SSH 的安全文件传输协议，用于在本地主机和远程主机之间加密传输文件。它是传统 `rcp`（远程复制）命令的安全替代品。

**形象理解：**
SCP 就像一个加密的快递服务——你把文件交给它，它通过 SSH 加密隧道（相当于 armored truck 装甲车）安全地把文件送到目的地。简单、快速、安全，但功能比较基础（只支持上传和下载，不支持列目录、断点续传等高级功能）。

**关键特性：**
- 基于 SSH 协议（端口 22），所有数据加密传输
- 使用 SSH 的认证机制（密码或公钥）
- 命令行工具，语法简单直观
- 传输速度快（开销小，比 SFTP 更快）
- 不支持断点续传、不支持列目录（功能不如 SFTP 丰富）

**SCP vs SFTP vs rsync：**
- SCP：最简单，适合一次性文件复制，速度快
- SFTP：功能丰富，支持断点续传、列目录、删除等操作
- rsync：最强大，支持增量同步（只传输变化的部分），适合大文件和定期备份""",
        "how": """**SCP 工作过程：**

1. **建立 SSH 连接**：客户端通过 SSH 连接到远程主机（端口 22）
2. **认证**：使用密码或公钥进行身份验证
3. **启动 scp 进程**：在远程主机上启动 scp 进程（或 sftp-server）
4. **传输文件**：
   - 读取源文件
   - 通过 SSH 加密通道传输文件数据（包括文件名、大小、权限等元数据）
   - 接收方写入目标文件
5. **关闭连接**：传输完成后关闭 SSH 连接

**SCP 协议内部流程（简化）：**
```
客户端 → 服务器: SSH 握手 + 认证
客户端 → 服务器: C0644 1234 file.txt  （文件权限、大小、名称）
客户端 → 服务器: [文件数据字节流]
客户端 → 服务器: \0  （传输结束标记）
服务器 → 客户端: \0  （确认接收完成）
```""",
        "header_fields": [
            {"field": "文件模式 (Mode)", "size": "可变", "desc": "文件权限，如 C0644（普通文件）或 D0755（目录）"},
            {"field": "文件长度 (Length)", "size": "可变", "desc": "文件的字节长度，如 1234"},
            {"field": "文件名 (Filename)", "size": "可变", "desc": "目标文件名"},
        ],
        "example": """**SCP 命令完整示例：**
```bash
# 基本用法：上传文件到远程
scp local.txt user@server:/home/user/
# 输出: local.txt  100%  1234  1.2KB/s  00:00

# 从远程下载文件到本地
scp user@server:/var/log/app.log ./

# 上传整个目录（-r 递归）
scp -r ./project user@server:/home/user/

# 指定 SSH 端口（-P 大写）
scp -P 2222 file.txt user@server:/path/

# 使用指定的 SSH 密钥（-i）
scp -i ~/.ssh/deploy_key app.tar.gz user@server:/opt/

# 限速传输（-l，单位 Kbit/s，避免占满带宽）
scp -l 8000 large_file.zip user@server:/tmp/

# 两台远程服务器之间传输（通过本地中转）
scp user1@server1:/path/file.txt user2@server2:/path/

# 保留文件的修改时间和权限（-p）
scp -p important.conf user@server:/etc/
```""",
        "use_cases": [
            "服务器配置文件的安全部署",
            "日志文件的安全下载和分析",
            "代码和脚本的安全传输",
            "自动化部署脚本中的文件分发",
            "备份文件的安全传输",
        ],
        "related": ["SSH", "SFTP", "TCP"],
        "tips": [
            "SCP 适合简单的文件复制，SFTP 功能更丰富（支持断点续传、列目录等）",
            "SCP 的 -r 参数可以递归复制整个目录",
            "SCP 的 -P（大写）指定端口，-p（小写）保留文件属性——注意大小写不同",
            "rsync 是更好的大文件传输方案，支持增量同步（只传输变化的部分）",
            "SCP 不验证服务器指纹的安全性（SSH 会验证），首次连接会提示信任",
            "在自动化脚本中，推荐使用 SSH 密钥认证而非密码，避免交互式提示",
        ],
    },

    # ══════════════════════════════════════════════════════════════
    #  TRANSPORT LAYER (OSI 4 / TCP/IP 3)
    # ══════════════════════════════════════════════════════════════

    "TCP": {
        "name": "TCP",
        "summary": "传输控制协议，面向连接的可靠传输",
        "what": """TCP（Transmission Control Protocol）是互联网核心传输协议，提供可靠的、面向连接的、基于字节流的通信服务。

**关键特性：**
- 面向连接：通信前需建立连接（三次握手）
- 可靠传输：确认、重传、校验和
- 有序传输：通过序列号保证数据顺序
- 流量控制：滑动窗口机制
- 拥塞控制：慢启动、拥塞避免、快速重传、快速恢复
- 全双工：双向同时通信""",
        "how": """**TCP 三次握手（建立连接）：**
1. 客户端 → 服务器：SYN（seq=x）—— "我要连接"
2. 服务器 → 客户端：SYN+ACK（seq=y, ack=x+1）—— "同意，我也准备好了"
3. 客户端 → 服务器：ACK（ack=y+1）—— "好的，连接建立"

**TCP 四次挥手（断开连接）：**
1. 客户端 → 服务器：FIN —— "我要断开"
2. 服务器 → 客户端：ACK —— "收到，我还有数据没发完"
3. 服务器 → 客户端：FIN —— "我也发完了，可以断开"
4. 客户端 → 服务器：ACK —— "好的，断开吧"

**TCP 拥塞控制：**
- 慢启动：指数增长窗口大小
- 拥塞避免：线性增长
- 快速重传：收到 3 个重复 ACK 立即重传
- 快速恢复：从拥塞避免阶段恢复""",
        "header_fields": [
            {"field": "源端口 (Source Port)", "size": "16bit", "desc": "发送方端口号，范围 0-65535"},
            {"field": "目的端口 (Destination Port)", "size": "16bit", "desc": "接收方端口号"},
            {"field": "序列号 (Sequence Number)", "size": "32bit", "desc": "本报文段数据的第一个字节的序号"},
            {"field": "确认号 (Acknowledgment)", "size": "32bit", "desc": "期望收到下一个字节的序号"},
            {"field": "数据偏移 (Data Offset)", "size": "4bit", "desc": "TCP 头部长度，单位为 4 字节"},
            {"field": "标志位 (Flags)", "size": "6bit", "desc": "URG/ACK/PSH/RST/SYN/FIN"},
            {"field": "窗口大小 (Window)", "size": "16bit", "desc": "接收窗口大小，用于流量控制"},
            {"field": "校验和 (Checksum)", "size": "16bit", "desc": "用于检测数据是否损坏"},
            {"field": "紧急指针 (Urgent Pointer)", "size": "16bit", "desc": "URG=1 时指示紧急数据的末尾位置"},
        ],
        "example": """**TCP 三次握手抓包（tcpdump）：**
```
# 客户端 192.168.1.10:54321 → 服务器 10.0.0.1:80
1. SYN     seq=1000                     →
2.          ←  SYN+ACK seq=2000, ack=1001
3. ACK     ack=2001                     →

# 数据传输
4. ACK     seq=1001, ack=2001, len=100  →
5.          ←  ACK seq=2001, ack=1101

# 四次挥手
6. FIN     seq=1101, ack=2001           →
7.          ←  ACK seq=2001, ack=1102
8.          ←  FIN seq=2001, ack=1102
9. ACK     seq=1102, ack=2002           →
```""",
        "use_cases": [
            "Web 浏览（HTTP/HTTPS over TCP）",
            "文件传输（FTP）",
            "邮件传输（SMTP）",
            "远程登录（SSH、Telnet）",
            "数据库连接",
        ],
        "related": ["UDP", "IP", "HTTP"],
        "algorithms": [
            {
                "name": "滑动窗口（Sliding Window）",
                "type": "流量控制",
                "desc": "TCP 使用滑动窗口进行流量控制。发送方维护一个发送窗口，窗口内的数据可以连续发送而无需等待确认。接收方通过 TCP 头部的 Window 字段通告自己的接收能力。窗口大小动态调整，防止发送方淹没接收方。",
                "steps": [
                    "发送方维护三个指针：SND.UNA（已发送未确认的最小序号）、SND.NXT（下一个要发送的序号）、SND.UNA + Window（窗口右边界）",
                    "窗口内的数据可以连续发送，无需等待 ACK",
                    "收到 ACK 后，SND.UNA 右移，窗口向前滑动",
                    "接收方通告的窗口大小为 0 时，发送方停止发送（零窗口探测机制定期询问）",
                ],
                "example": """窗口大小 = 4，已发送 seq 1-4：
发送方: [1✓ 2✓ 3✓ 4✓ | 5  6  7  8 | 9  10 ...]
         ↑已确认         ↑窗口内(可发)  ↑窗口外(不可发)

收到 ACK=3（确认 1、2）：
发送方: [  1✓ 2✓ 3✓ 4✓ | 5  6  7  8 | 9  10 ...]
                   ↑SND.UNA  ↑窗口右移

收到 ACK=5（确认 3、4）：
发送方: [      3✓ 4✓ 5✓ | 6  7  8  9 | 10 ...]
                       ↑SND.UNA  ↑继续右移""",
            },
            {
                "name": "慢启动（Slow Start）",
                "type": "拥塞控制",
                "desc": "TCP 连接刚建立时，发送方不知道网络的承载能力，从一个小窗口（初始拥塞窗口 cwnd=1 MSS）开始，每收到一个 ACK 就将 cwnd 翻倍（指数增长），直到达到慢启动阈值（ssthresh）。名字虽然叫「慢」启动，但实际上是指数增长——只是起点很低。",
                "steps": [
                    "初始 cwnd = 1 MSS（约 1460 字节），ssthresh = 65535（或更大）",
                    "每收到一个 ACK，cwnd += 1 MSS（等效于每 RTT 翻倍）",
                    "当 cwnd >= ssthresh 时，进入拥塞避免阶段",
                    "如果检测到丢包（3个重复ACK或超时），将 ssthresh = cwnd/2，cwnd 重置",
                ],
                "example": """RTT 1: cwnd=1   → 发送 1 个段
RTT 2: cwnd=2   → 发送 2 个段
RTT 3: cwnd=4   → 发送 4 个段
RTT 4: cwnd=8   → 发送 8 个段
RTT 5: cwnd=16  → 发送 16 个段 (假设 ssthresh=16)
RTT 6: cwnd=17  → 进入拥塞避免（线性增长）""",
            },
            {
                "name": "拥塞避免（Congestion Avoidance）",
                "type": "拥塞控制",
                "desc": "当 cwnd 达到 ssthresh 后，TCP 从指数增长切换为线性增长——每个 RTT 只增加 1 MSS，避免过快注入数据导致网络拥塞。这是 TCP 的「小心翼翼」阶段。",
                "steps": [
                    "cwnd >= ssthresh 时进入拥塞避免",
                    "每收到一个 ACK，cwnd += MSS × (MSS / cwnd)（等效于每 RTT 增加 1 MSS）",
                    "如果收到 3 个重复 ACK → 快速重传 + 快速恢复",
                    "如果超时 → ssthresh = cwnd/2，cwnd = 1 MSS，重新慢启动",
                ],
                "example": """RTT 5: cwnd=16 (ssthresh=16, 进入拥塞避免)
RTT 6: cwnd=17 (+1)
RTT 7: cwnd=18 (+1)
RTT 8: cwnd=19 (+1)
...
检测到丢包: ssthresh = 19/2 = 9, cwnd 重置""",
            },
            {
                "name": "快速重传（Fast Retransmit）",
                "type": "丢包恢复",
                "desc": "当发送方连续收到 3 个重复的 ACK（即同一个 ACK 号出现 4 次）时，认为该序号对应的段丢失了，立即重传该段，而不需要等待超时定时器。这比超时重传快得多。",
                "steps": [
                    "接收方收到乱序的段时，重复发送最后一个连续段的 ACK",
                    "发送方收到 3 个重复 ACK（共 4 个相同 ACK）",
                    "立即重传丢失的段",
                    "进入快速恢复阶段",
                ],
                "example": """发送: seq 1, 2, 3, 4, 5
接收: seq 1✓, 2✓, 4✓(乱序), 5✓(乱序)
接收方发送: ACK=3, ACK=3, ACK=3 (重复 ACK 3 次)
发送方收到 3 个重复 ACK=3 → 立即重传 seq 3""",
            },
            {
                "name": "快速恢复（Fast Recovery）",
                "type": "拥塞控制",
                "desc": "快速重传之后进入快速恢复。将 ssthresh 设为 cwnd 的一半，然后将 cwnd 设为 ssthresh + 3（因为收到了 3 个重复 ACK，说明有 3 个段到达了接收方），之后每个重复 ACK 将 cwnd 加 1。收到新的 ACK 后进入拥塞避免阶段。",
                "steps": [
                    "ssthresh = cwnd / 2",
                    "cwnd = ssthresh + 3（3 个重复 ACK 暗示 3 个段已到达）",
                    "每收到一个重复 ACK，cwnd += 1（膨胀窗口）",
                    "收到新的 ACK（非重复）后，cwnd = ssthresh，进入拥塞避免",
                ],
                "example": """丢包前: cwnd=20, ssthresh=65535
收到 3 个重复 ACK:
  ssthresh = 20/2 = 10
  cwnd = 10 + 3 = 13
再收到重复 ACK: cwnd = 14, 15...
收到新 ACK: cwnd = ssthresh = 10, 进入拥塞避免""",
            },
            {
                "name": "TCP CUBIC",
                "type": "拥塞控制（现代算法）",
                "desc": "CUBIC 是 Linux 默认的 TCP 拥塞控制算法（2006 年）。它使用三次函数（cubic function）来计算窗口增长，而不是传统的线性增长。CUBIC 在高带宽延迟积（BDP）网络中表现更好，能更快地恢复到丢包前的窗口大小。",
                "steps": [
                    "丢包后，记录丢包时的窗口大小为 W_max",
                    "ssthresh = W_max × β（β=0.7，丢包后保留 70% 的窗口）",
                    "窗口按三次函数增长：W(t) = C(t-K)³ + W_max，其中 K = (W_max × β / C)^(1/3)",
                    "在 W_max 附近增长变慢（探测最优窗口），远离 W_max 时增长加快",
                ],
                "example": """丢包时 W_max = 100
β = 0.7, ssthresh = 70
CUBIC 窗口增长曲线:
  t=0:  cwnd=70
  t=1:  cwnd=72  (缓慢增长，接近 W_max)
  t=2:  cwnd=78
  t=3:  cwnd=90  (加速增长)
  t=4:  cwnd=100 (到达 W_max)
  t=5:  cwnd=101 (超过 W_max，缓慢探测)""",
            },
        ],
        "tips": [
            "三次握手防止历史连接的误建立",
            "四次挥手是因为 TCP 是全双工，每个方向需要单独关闭",
            "TIME_WAIT 状态等待 2MSL，确保对方收到最后的 ACK",
            "TCP 的校验和覆盖头部+数据+伪首部",
            "滑动窗口大小决定发送方可以连续发送多少数据",
            "慢启动并不慢——窗口指数增长，只是起点低",
            "现代 Linux 默认使用 CUBIC 拥塞控制算法",
        ],
    },

    "UDP": {
        "name": "UDP",
        "summary": "用户数据报协议，无连接的快速传输",
        "what": """UDP（User Datagram Protocol）是一种简单的传输层协议，提供无连接的、不可靠的数据报服务。它只在 IP 的基础上增加了端口寻址和校验和。

**关键特性：**
- 无连接：不需要建立连接，直接发送
- 不可靠：不保证送达、不保证顺序
- 速度快：头部开销小（8字节 vs TCP 20字节）
- 支持一对多、多对多通信（广播、组播）""",
        "how": """**UDP 工作过程：**

1. 应用程序将数据交给 UDP
2. UDP 添加头部（源端口、目的端口、长度、校验和）
3. 交给 IP 层发送
4. 接收方 UDP 检查校验和，将数据交给对应端口的应用

**UDP 没有：**
- 没有连接建立/断开
- 没有确认和重传
- 没有流量控制
- 没有拥塞控制
- 没有顺序保证""",
        "header_fields": [
            {"field": "源端口 (Source Port)", "size": "16bit", "desc": "发送方端口号（可选，0 表示不使用）"},
            {"field": "目的端口 (Destination Port)", "size": "16bit", "desc": "接收方端口号"},
            {"field": "长度 (Length)", "size": "16bit", "desc": "UDP 头部+数据的总长度（最小 8 字节）"},
            {"field": "校验和 (Checksum)", "size": "16bit", "desc": "可选（IPv4），必选（IPv6），用于检测数据损坏"},
        ],
        "example": """**UDP 数据报结构：**
```
 0                   1                   2                   3
 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|          Source Port          |       Destination Port        |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|            Length             |           Checksum            |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                             Data                              |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+

示例：DNS 查询
源端口: 12345
目的端口: 53
长度: 32 字节
数据: DNS 查询请求
```""",
        "use_cases": [
            "DNS 域名解析",
            "视频/音频流媒体（实时性优先）",
            "在线游戏（低延迟优先）",
            "DHCP 动态主机配置",
            "SNMP 网络管理",
            "VoIP 语音通话",
        ],
        "related": ["TCP", "IP", "DNS"],
        "tips": [
            "UDP 适合对实时性要求高、对可靠性要求低的场景",
            "DNS 用 UDP 是因为查询数据小且需要快速响应",
            "应用层可以自己实现可靠性（如 QUIC 协议）",
            "UDP 首部只有 8 字节，比 TCP 的 20 字节更轻量",
            "UDP 支持广播和组播，TCP 不支持",
        ],
    },

    "SCTP": {
        "name": "SCTP",
        "summary": "流控制传输协议，支持多流、多宿主",
        "what": """SCTP（Stream Control Transmission Protocol）是一种传输层协议，结合了 TCP 的可靠性和 UDP 的消息边界特性，支持多流和多宿主。

**关键特性：**
- 面向连接，可靠传输（类似 TCP）
- 支持多流（Multi-streaming）：一个连接中的多个独立流
- 支持多宿主（Multi-homing）：一个端点可以有多个 IP 地址
- 消息边界：保留应用层消息的边界（不像 TCP 是字节流）""",
        "how": """**SCTP 四次握手：**
1. 客户端发送 INIT
2. 服务器返回 INIT-ACK（包含 Cookie）
3. 客户端发送 COOKIE-ECHO
4. 服务器返回 COOKIE-ACK

**多流特性：**
- 一个 SCTP 关联中可以有多个独立的流
- 某个流的阻塞不会影响其他流
- 避免了 TCP 的队头阻塞（Head-of-Line Blocking）问题""",
        "header_fields": [
            {"field": "源端口", "size": "16bit", "desc": "发送方端口号"},
            {"field": "目的端口", "size": "16bit", "desc": "接收方端口号"},
            {"field": "验证标签", "size": "32bit", "desc": "关联标识符"},
            {"field": "校验和", "size": "32bit", "desc": "CRC32c 校验"},
        ],
        "example": """**SCTP 在电信中的应用：**
```
SCTP 常用于电信信令协议：
- SIGTRAN（SS7 over IP）
- Diameter 协议（AAA 服务）
- WebRTC 的数据通道

# 查看 SCTP 连接
sctp -d
```""",
        "use_cases": [
            "电信信令（SIGTRAN/Diameter）",
            "WebRTC 数据通道",
            "需要多流的实时通信",
        ],
        "related": ["TCP", "UDP"],
        "tips": [
            "SCTP 四次握手防止 SYN Flood 攻击（Cookie 机制）",
            "多流避免了 TCP 的队头阻塞问题",
            "WebRTC 使用 SCTP 作为数据通道的传输协议",
            "Linux 内核原生支持 SCTP，Windows 需要第三方实现",
        ],
    },

    # ══════════════════════════════════════════════════════════════
    #  NETWORK LAYER (OSI 3 / TCP/IP 2)
    # ══════════════════════════════════════════════════════════════

    "IPv4": {
        "name": "IPv4",
        "summary": "互联网协议第4版，32位地址",
        "what": """IPv4（Internet Protocol version 4）是互联网的核心网络层协议，负责将数据包从源主机路由到目的主机。使用 32 位地址，约有 43 亿个可用地址。

**关键特性：**
- 32 位地址，点分十进制表示（如 192.168.1.1）
- 无连接协议，不保证可靠传输
- 支持分片和重组
- 使用 TTL 防止数据包无限循环""",
        "how": """**IPv4 数据传输过程：**

1. **封装**：传输层段加上 IP 头部，形成 IP 数据包
2. **路由查找**：根据目的 IP 查询路由表，确定下一跳
3. **转发**：将数据包发送到下一跳路由器
4. **重复**：每经过一个路由器重复步骤 2-3
5. **送达**：到达目的网络后，交给目的主机

**IP 地址分类：**
- A 类：1.0.0.0 - 126.255.255.255（大型网络）
- B 类：128.0.0.0 - 191.255.255.255（中型网络）
- C 类：192.0.0.0 - 223.255.255.255（小型网络）
- D 类：224.0.0.0 - 239.255.255.255（组播）
- E 类：240.0.0.0 - 255.255.255.255（保留）

**私有地址（RFC 1918）：**
- 10.0.0.0/8
- 172.16.0.0/12
- 192.168.0.0/16""",
        "header_fields": [
            {"field": "版本 (Version)", "size": "4bit", "desc": "IP 版本号，IPv4 为 4"},
            {"field": "首部长度 (IHL)", "size": "4bit", "desc": "IP 头部长度，单位为 4 字节（最小 5，即 20 字节）"},
            {"field": "服务类型 (TOS/DSCP)", "size": "8bit", "desc": "服务质量标记，用于 QoS"},
            {"field": "总长度 (Total Length)", "size": "16bit", "desc": "IP 数据包总长度（头部+数据），最大 65535 字节"},
            {"field": "标识 (Identification)", "size": "16bit", "desc": "用于分片重组的标识符"},
            {"field": "标志 (Flags)", "size": "3bit", "desc": "DF(不分片)、MF(还有更多分片)"},
            {"field": "片偏移 (Fragment Offset)", "size": "13bit", "desc": "分片在原始数据中的位置"},
            {"field": "TTL (Time To Live)", "size": "8bit", "desc": "生存时间，每经过一个路由器减1，防止无限循环"},
            {"field": "协议 (Protocol)", "size": "8bit", "desc": "上层协议：ICMP(1)、TCP(6)、UDP(17)"},
            {"field": "首部校验和 (Header Checksum)", "size": "16bit", "desc": "仅校验 IP 头部"},
            {"field": "源 IP (Source Address)", "size": "32bit", "desc": "发送方 IP 地址"},
            {"field": "目的 IP (Destination Address)", "size": "32bit", "desc": "接收方 IP 地址"},
        ],
        "example": """**IP 数据包示例：**
```
版本: 4
首部长度: 5 (20 字节)
总长度: 60 字节
TTL: 64
协议: 6 (TCP)
源 IP: 192.168.1.100
目的 IP: 93.184.216.34

# traceroute 查看路由路径
$ traceroute www.example.com
 1  192.168.1.1     1.234 ms
 2  10.0.0.1        5.678 ms
 3  203.0.113.1     12.345 ms
 ...
15  93.184.216.34   45.678 ms
```""",
        "use_cases": [
            "互联网数据传输的基础",
            "所有上层协议（TCP/UDP/ICMP）的载体",
            "路由和数据包转发",
        ],
        "related": ["IPv6", "ICMP", "ARP", "TCP", "UDP"],
        "tips": [
            "IPv4 地址即将耗尽，IPv6 是解决方案",
            "NAT 技术通过私有地址+端口映射缓解地址不足",
            "CIDR 无类别域间路由取代了传统的 A/B/C 分类",
            "TTL 每经过一个路由器减 1，到 0 时丢弃并发送 ICMP 超时",
            "IP 是不可靠的，可靠性由上层（TCP）保证",
        ],
    },

    "IPv6": {
        "name": "IPv6",
        "summary": "互联网协议第6版，128位地址",
        "what": """IPv6（Internet Protocol version 6）是 IPv4 的下一代协议，使用 128 位地址，彻底解决地址耗尽问题，并改进了安全性、自动配置等特性。

**关键特性：**
- 128 位地址，约 3.4×10^38 个地址
- 内置 IPSec 支持
- 无需 NAT（地址充足）
- 自动配置（SLAAC）
- 简化的头部格式，提高处理效率""",
        "how": """**IPv6 改进：**

1. **更大的地址空间**：128 位 vs 32 位
2. **简化的头部**：固定 40 字节基础头部，路由器处理更快
3. **无分片**：使用路径 MTU 发现，中间路由器不分片
4. **自动配置**：设备可以自动获取 IPv6 地址（SLAAC）
5. **邻居发现协议（NDP）**：替代 ARP

**IPv6 地址表示：**
- 冒号分隔的十六进制：2001:0db8:85a3:0000:0000:8a2e:0370:7334
- 简写规则：前导零可省略，连续全零可缩写为 ::""",
        "header_fields": [
            {"field": "版本 (Version)", "size": "4bit", "desc": "IP 版本号，IPv6 为 6"},
            {"field": "流标签 (Flow Label)", "size": "20bit", "desc": "标识同一流的数据包，用于 QoS"},
            {"field": "负载长度 (Payload Length)", "size": "16bit", "desc": "扩展头部+数据的长度"},
            {"field": "下一个首部 (Next Header)", "size": "8bit", "desc": "标识下一个头部类型（类似 IPv4 的协议字段）"},
            {"field": "跳数限制 (Hop Limit)", "size": "8bit", "desc": "类似 IPv4 的 TTL"},
            {"field": "源地址 (Source Address)", "size": "128bit", "desc": "发送方 IPv6 地址"},
            {"field": "目的地址 (Destination Address)", "size": "128bit", "desc": "接收方 IPv6 地址"},
        ],
        "example": """**IPv6 地址示例：**
```
完整写法:
2001:0db8:85a3:0000:0000:8a2e:0370:7334

简写:
2001:db8:85a3::8a2e:370:7334

环回地址:
::1

链路本地地址:
fe80::1

# ping IPv6
ping6 ::1
ping6 2001:db8::1

# 查看 IPv6 地址
ip -6 addr show
```""",
        "use_cases": [
            "下一代互联网协议",
            "物联网设备（地址需求量大）",
            "移动网络（5G 核心网）",
            "企业内网部署",
        ],
        "related": ["IPv4", "ICMP"],
        "tips": [
            "IPv6 不需要 NAT，每个设备都可以有公网地址",
            "IPv6 取代了 ARP，使用 NDP（邻居发现协议）",
            "::1 是 IPv6 的环回地址，相当于 IPv4 的 127.0.0.1",
            "IPv6 过渡技术：双栈、隧道、NAT64",
            "IPv6 头部固定 40 字节，没有校验和字段（由上层保证）",
        ],
    },

    "ICMP": {
        "name": "ICMP",
        "summary": "互联网控制报文协议，错误报告和网络诊断",
        "what": """ICMP（Internet Control Message Protocol）是 IP 层的辅助协议，用于报告错误和进行网络诊断。ping 和 traceroute 都基于 ICMP。

**关键特性：**
- 协议号 1
- 不传输用户数据，只传控制信息
- 常见消息：Echo Request/Reply（ping）、Destination Unreachable、Time Exceeded""",
        "how": """**ICMP 消息类型：**

**差错报告消息：**
- Destination Unreachable（类型3）：目标不可达
- Time Exceeded（类型11）：TTL 超时（traceroute 的原理）
- Redirect（类型5）：重定向路由

**查询消息：**
- Echo Request（类型8）/ Echo Reply（类型0）：ping 命令
- Timestamp Request/Reply：时间戳查询

**traceroute 原理：**
1. 发送 TTL=1 的包，第一跳路由器返回 ICMP Time Exceeded
2. 发送 TTL=2 的包，第二跳路由器返回
3. 重复直到到达目标，每跳返回的路由器 IP 就是路径""",
        "header_fields": [
            {"field": "类型 (Type)", "size": "8bit", "desc": "消息类型：0(Echo Reply)、3(Dest Unreachable)、8(Echo Request)、11(Time Exceeded)"},
            {"field": "代码 (Code)", "size": "8bit", "desc": "消息子类型，如类型3的代码0=网络不可达、1=主机不可达"},
            {"field": "校验和 (Checksum)", "size": "16bit", "desc": "ICMP 消息的校验和"},
            {"field": "标识符 (Identifier)", "size": "16bit", "desc": "ping 的进程标识"},
            {"field": "序列号 (Sequence Number)", "size": "16bit", "desc": "ping 的序列号"},
        ],
        "example": """**ping 命令：**
```
$ ping www.example.com
PING www.example.com (93.184.216.34): 56 data bytes
64 bytes from 93.184.216.34: icmp_seq=0 ttl=56 time=12.345 ms
64 bytes from 93.184.216.34: icmp_seq=1 ttl=56 time=11.234 ms
64 bytes from 93.184.216.34: icmp_seq=2 ttl=56 time=13.456 ms

--- www.example.com ping statistics ---
3 packets transmitted, 3 received, 0% packet loss
```

**traceroute 命令：**
```
$ traceroute www.example.com
 1  gateway (192.168.1.1)  1.234 ms
 2  10.0.0.1              5.678 ms
 3  203.0.113.1           12.345 ms
 ...
15  93.184.216.34         45.678 ms
```""",
        "use_cases": [
            "网络连通性测试（ping）",
            "路由路径追踪（traceroute）",
            "网络故障诊断",
            "Path MTU 发现",
        ],
        "related": ["IPv4", "IPv6"],
        "tips": [
            "ping 发送 ICMP Echo Request，目标回复 Echo Reply",
            "traceroute 利用 TTL 递增 + ICMP Time Exceeded",
            "ICMP 不可靠，不保证消息一定送达",
            "很多防火墙会屏蔽 ICMP，导致 ping 不通但服务正常",
            "ICMPv6 在 IPv6 中承担了更多功能（替代 ARP 的 NDP 就基于 ICMPv6）",
        ],
    },

    "ARP": {
        "name": "ARP",
        "summary": "地址解析协议，将 IP 地址解析为 MAC 地址",
        "what": """ARP（Address Resolution Protocol）用于在局域网中将 IP 地址解析为 MAC 地址。当主机知道目标 IP 但不知道 MAC 地址时，使用 ARP 广播查询。

**关键特性：**
- 工作在数据链路层和网络层之间
- 使用广播请求、单播响应
- 结果缓存在 ARP 表中（通常 20 分钟过期）
- 只在局域网内有效""",
        "how": """**ARP 解析过程：**

1. 主机 A 要发送数据给 192.168.1.2，但不知道其 MAC 地址
2. 主机 A 广播 ARP 请求："谁的 IP 是 192.168.1.2？请告诉 192.168.1.1"
3. 局域网内所有主机都收到请求
4. 192.168.1.2 发现是自己的 IP，单播回复："我是 192.168.1.2，MAC 是 AA:BB:CC:DD:EE:FF"
5. 主机 A 将 IP-MAC 映射存入 ARP 缓存

**免费 ARP（Gratuitous ARP）：**
- 主机启动时广播自己的 IP-MAC 映射
- 用于检测 IP 地址冲突""",
        "header_fields": [
            {"field": "硬件类型 (Hardware Type)", "size": "2字节", "desc": "硬件类型：1=以太网"},
            {"field": "协议类型 (Protocol Type)", "size": "2字节", "desc": "协议类型：0x0800=IPv4"},
            {"field": "硬件地址长度", "size": "1字节", "desc": "MAC 地址长度：6"},
            {"field": "协议地址长度", "size": "1字节", "desc": "IP 地址长度：4"},
            {"field": "操作码 (Opcode)", "size": "2字节", "desc": "1=ARP 请求，2=ARP 应答"},
            {"field": "发送方 MAC", "size": "6字节", "desc": "发送方的 MAC 地址"},
            {"field": "发送方 IP", "size": "4字节", "desc": "发送方的 IP 地址"},
            {"field": "目标 MAC", "size": "6字节", "desc": "请求时为全0，应答时为目标的 MAC"},
            {"field": "目标 IP", "size": "4字节", "desc": "要解析的目标 IP 地址"},
        ],
        "example": """**ARP 抓包：**
```
# ARP 请求（广播）
Who has 192.168.1.2? Tell 192.168.1.1
发送方 MAC: 00:11:22:33:44:55
发送方 IP: 192.168.1.1
目标 MAC: 00:00:00:00:00:00 (未知)
目标 IP: 192.168.1.2

# ARP 应答（单播）
192.168.1.2 is at AA:BB:CC:DD:EE:FF
发送方 MAC: AA:BB:CC:DD:EE:FF
发送方 IP: 192.168.1.2

# 查看 ARP 缓存
arp -a
# 或
ip neigh show
```""",
        "use_cases": [
            "局域网内 IP 到 MAC 地址解析",
            "交换机 MAC 地址表学习",
            "网络故障排查",
        ],
        "related": ["IPv4", "Ethernet"],
        "algorithms": [
            {
                "name": "ARP 地址解析算法",
                "type": "地址解析",
                "desc": "当主机需要将 IP 地址解析为 MAC 地址时，ARP 通过「广播请求 + 单播响应」的方式完成解析。结果会被缓存以减少后续的广播请求。整个过程利用了以太网的广播能力——同一网段的所有设备都能收到 ARP 请求。",
                "steps": [
                    "1. 检查本地 ARP 缓存表，如果已有该 IP 的映射，直接使用",
                    "2. 缓存未命中，构造 ARP 请求帧：源 MAC=自己，目标 MAC=FF:FF:FF:FF:FF:FF（广播）",
                    "3. 广播 ARP 请求：「谁的 IP 是 192.168.1.2？请告诉 192.168.1.1」",
                    "4. 局域网内所有设备都收到请求，只有 IP 匹配的设备回复",
                    "5. 目标设备单播回复：「我是 192.168.1.2，MAC 是 AA:BB:CC:DD:EE:FF」",
                    "6. 发送方将 IP-MAC 映射存入 ARP 缓存（通常 20 分钟过期）",
                    "7. 用获取到的 MAC 地址封装以太网帧，发送数据",
                ],
                "example": """ARP 解析过程（抓包）:

1. 主机 192.168.1.1 要发送数据给 192.168.1.2
   ARP 缓存中没有 192.168.1.2 的记录

2. 发送 ARP 广播请求:
   Ethernet: dst=FF:FF:FF:FF:FF:FF src=00:11:22:33:44:55 type=0x0806
   ARP: opcode=1(请求)
        sender_mac=00:11:22:33:44:55
        sender_ip=192.168.1.1
        target_mac=00:00:00:00:00:00 (未知)
        target_ip=192.168.1.2

3. 192.168.1.2 收到请求，发现是自己的 IP，单播回复:
   Ethernet: dst=00:11:22:33:44:55 src=AA:BB:CC:DD:EE:FF type=0x0806
   ARP: opcode=2(应答)
        sender_mac=AA:BB:CC:DD:EE:FF
        sender_ip=192.168.1.2
        target_mac=00:11:22:33:44:55
        target_ip=192.168.1.1

4. 主机 192.168.1.1 更新 ARP 缓存:
   192.168.1.2 → AA:BB:CC:DD:EE:FF (20分钟过期)

跨网络解析:
192.168.1.1 要访问 10.0.0.1 (不同网段)
→ ARP 解析的是网关 192.168.1.1 的 MAC 地址
→ 数据发给网关，由网关转发""",
            },
        ],
        "tips": [
            "ARP 只在局域网内有效，跨网络需要解析网关的 MAC",
            "ARP 欺骗/毒化是常见的局域网攻击手段",
            "IPv6 使用 NDP（邻居发现协议）替代 ARP",
            "arp -a 查看 ARP 缓存，arp -d 清除缓存",
            "免费 ARP 可以检测 IP 地址冲突",
            "ARP 请求是广播，ARP 应答是单播",
        ],
    },

    "OSPF": {
        "name": "OSPF",
        "summary": "开放最短路径优先，链路状态路由协议",
        "what": """OSPF（Open Shortest Path First）是一种内部网关协议（IGP），使用链路状态算法计算最短路径。是大型企业网络最常用的路由协议。

**关键特性：**
- 开放标准（RFC 2328）
- 使用 Dijkstra 算法计算最短路径
- 支持区域（Area）划分，减少路由更新开销
- 支持 VLSM 和 CIDR
- 收敛速度快""",
        "how": """**OSPF 工作过程：**

1. **建立邻居关系**：路由器发送 Hello 包发现邻居
2. **交换链路状态信息**：发送 LSA（链路状态通告）描述网络拓扑
3. **构建 LSDB**：所有路由器拥有相同的链路状态数据库
4. **计算最短路径**：使用 Dijkstra（SPF）算法计算到每个网络的最短路径
5. **生成路由表**：将最短路径加入路由表

**OSPF 区域：**
- Area 0（骨干区域）：所有区域必须连接到 Area 0
- 非骨干区域：减少 LSA 泛洪范围""",
        "header_fields": [
            {"field": "版本", "size": "1字节", "desc": "OSPF 版本：2（IPv4）"},
            {"field": "类型", "size": "1字节", "desc": "包类型：1(Hello)、2(Database Description)、3(Link State Request)、4(Link State Update)、5(Link State Ack)"},
            {"field": "包长度", "size": "2字节", "desc": "OSPF 包总长度"},
            {"field": "路由器 ID", "size": "4字节", "desc": "发送路由器的标识"},
            {"field": "区域 ID", "size": "4字节", "desc": "所属区域"},
            {"field": "校验和", "size": "2字节", "desc": "包校验和"},
        ],
        "example": """**OSPF 配置示例（Cisco）：**
```
router ospf 1
  router-id 1.1.1.1
  network 192.168.1.0 0.0.0.255 area 0
  network 10.0.0.0 0.0.0.255 area 1

# 查看 OSPF 邻居
show ip ospf neighbor

# 查看 OSPF 路由
show ip route ospf
```""",
        "use_cases": [
            "大型企业内部路由",
            "ISP 内部路由",
            "数据中心网络",
        ],
        "related": ["BGP", "IPv4"],
        "algorithms": [
            {
                "name": "Dijkstra 最短路径优先算法（SPF）",
                "type": "路由计算",
                "desc": "OSPF 的核心算法。每个路由器以自己为根，计算到网络中所有其他节点的最短路径树。算法基于链路状态数据库（LSDB），使用链路开销（Cost）作为度量值。时间复杂度 O(N²)，其中 N 是节点数。",
                "steps": [
                    "初始化：将自己标记为已知（距离=0），所有邻居距离=链路Cost，其他节点距离=∞",
                    "从未知节点中选择距离最小的节点 N，标记为已知",
                    "对于 N 的每个未知邻居 M，计算经 N 到 M 的距离 d = dist(N) + cost(N,M)",
                    "如果 d < dist(M)，更新 dist(M) = d，记录前驱节点为 N",
                    "重复步骤 2-4，直到所有节点都已知",
                ],
                "example": """网络拓扑：
    A ---1--- B ---2--- C
    |                   |
    3                   1
    |                   |
    D --------4-------- E

以 A 为根计算最短路径树：
第1轮: 已知={A}, dist={A:0, B:1, D:3, C:∞, E:∞}
       选择 B(距离1)
第2轮: 已知={A,B}, dist={A:0, B:1, D:3, C:3, E:∞}
       选择 D(距离3) 或 C(距离3)
第3轮: 已知={A,B,D}, dist={A:0, B:1, D:3, C:3, E:7}
       选择 C(距离3)
第4轮: 已知={A,B,D,C}, dist={A:0, B:1, D:3, C:3, E:4}
       选择 E(距离4)

A 的路由表:
目的  下一跳  开销
B     B       1
C     B       3
D     D       3
E     B       4""",
            },
            {
                "name": "DR/BDR 选举算法",
                "type": "邻居管理",
                "desc": "在多路访问网络（如以太网）中，如果 N 个路由器两两建立邻接关系，会产生 N(N-1)/2 个邻接关系，LSA 泛洪会非常频繁。OSPF 通过选举 DR（指定路由器）和 BDR（备份指定路由器）来减少邻接关系数量——所有路由器只与 DR/BDR 建立完全邻接关系。",
                "steps": [
                    "Hello 包中携带 Priority（优先级，0-255，默认 1）和 Router ID",
                    "Priority 最高的路由器成为 DR（Priority=0 的路由器不参与选举）",
                    "Priority 相同时，Router ID 最大的成为 DR",
                    "第二高的成为 BDR",
                    "DR/BDR 选举是非抢占的——一旦选出，即使更高优先级的路由器加入也不会更换",
                ],
                "example": """以太网段上有 4 台路由器:
R1(Priority=100, RID=1.1.1.1)
R2(Priority=200, RID=2.2.2.2)
R3(Priority=200, RID=3.3.3.3)
R4(Priority=0,   RID=4.4.4.4)  ← 不参与选举

选举结果:
DR  = R3 (Priority=200, RID最大)
BDR = R2 (Priority=200, RID第二大)
R1  = DROther (只与DR/BDR建立邻接)

邻接关系数: 无DR时=6(4×3/2), 有DR时=3(与DR和BDR各建立)""",
            },
        ],
        "tips": [
            "OSPF 使用组播 224.0.0.5（所有路由器）和 224.0.0.6（DR/BDR）",
            "Hello 包默认每 10 秒发送一次，40 秒未收到认为邻居失效",
            "DR（指定路由器）和 BDR（备份指定路由器）减少邻接关系数量",
            "OSPF 的度量值是 Cost = 10^8 / 带宽(bps)",
            "Dijkstra 算法在大型网络中可能产生 SPF 震荡，需要合理划分区域",
        ],
    },

    "BGP": {
        "name": "BGP",
        "summary": "边界网关协议，自治系统间路由协议",
        "what": """BGP（Border Gateway Protocol）是互联网的核心路由协议，用于在不同自治系统（AS）之间交换路由信息。互联网的全球路由就是靠 BGP 实现的。

**关键特性：**
- 端口 179
- 路径矢量协议（不是距离矢量或链路状态）
- 基于策略的路由（管理员可以灵活控制路由策略）
- eBGP：不同 AS 之间；iBGP：同一 AS 内部
- 是互联网骨干路由的唯一协议""",
        "how": """**BGP 工作过程：**

1. **建立 TCP 连接**：BGP 使用 TCP 端口 179 建立可靠连接
2. **Open 消息**：交换 AS 号、BGP 版本等参数
3. **Keepalive**：定期发送 Keepalive 保持连接
4. **Update 消息**：交换路由信息（前缀+路径属性）
5. **路由选择**：根据路径属性（AS_PATH、LOCAL_PREF、MED 等）选择最佳路由

**路径属性：**
- AS_PATH：经过的 AS 列表（防环+选路）
- LOCAL_PREF：本地优先级（越大越优先）
- MED：多出口鉴别器（告诉邻居优选哪个入口）""",
        "header_fields": [
            {"field": "标记 (Marker)", "size": "16字节", "desc": "用于认证，全1表示无认证"},
            {"field": "长度 (Length)", "size": "2字节", "desc": "BGP 消息总长度"},
            {"field": "类型 (Type)", "size": "1字节", "desc": "消息类型：1(Open)、2(Update)、3(Notification)、4(Keepalive)"},
        ],
        "example": """**BGP 配置示例（Cisco）：**
```
router bgp 65001
  neighbor 203.0.113.1 remote-as 65002
  network 192.168.0.0 mask 255.255.0.0

# 查看 BGP 邻居
show ip bgp summary

# 查看 BGP 路由表
show ip bgp

# BGP 路由选择过程：
# 1. 最高 LOCAL_PREF
# 2. 最短 AS_PATH
# 3. 最低 ORIGIN
# 4. 最低 MED
# 5. eBGP 优于 iBGP
# 6. 最近的下一跳
```""",
        "use_cases": [
            "ISP 之间交换路由（互联网骨干）",
            "大型企业多出口路由",
            "数据中心互联",
        ],
        "related": ["OSPF", "TCP"],
        "algorithms": [
            {
                "name": "BGP 最佳路径选择算法",
                "type": "路由选择",
                "desc": "BGP 收到多条到达同一目的网络的路由时，需要按照严格的优先级顺序选择最佳路径。这个算法是 BGP 的核心，决定了互联网流量的实际走向。管理员可以通过设置路径属性（如 LOCAL_PREF、AS_PATH、MED）来影响选路结果。",
                "steps": [
                    "1. 最高 LOCAL_PREF（本地优先级，默认100，越大越优先）",
                    "2. 最短 AS_PATH（经过的 AS 数量越少越好）",
                    "3. 最低 ORIGIN 类型（IGP < EGP < Incomplete）",
                    "4. 最低 MED（多出口鉴别器，越小越优先）",
                    "5. eBGP 路由优先于 iBGP 路由",
                    "6. 到下一跳的 IGP 度量值最小的路径",
                    "7. 最小的 Router ID",
                ],
                "example": """到达 10.0.0.0/8 的两条路由:
路由A: LOCAL_PREF=200, AS_PATH=65001 65002, ORIGIN=IGP
路由B: LOCAL_PREF=100, AS_PATH=65001, ORIGIN=IGP

选择过程:
1. LOCAL_PREF: A=200 > B=100 → 选择 A
(后续步骤不需要比较)

如果 LOCAL_PREF 相同:
2. AS_PATH 长度: A=2跳, B=1跳 → 选择 B (AS_PATH更短)""",
            },
        ],
        "tips": [
            "BGP 是互联网的路由协议，所有 ISP 之间都用 BGP",
            "AS 号：16 位（0-65535），私有 AS 64512-65535",
            "BGP 使用 TCP 保证可靠传输，不需要自己实现重传",
            "BGP 路由泄露可能导致流量劫持（如 2019 年 Cloudflare 事件）",
            "BGP 的收敛速度较慢，但策略灵活性高",
            "LOCAL_PREF 是最优先的选路属性，常用于控制出站流量",
        ],
    },

    "NAT": {
        "name": "NAT",
        "summary": "网络地址转换，将私有 IP 转换为公有 IP",
        "what": """NAT（Network Address Translation）在路由器上将私有 IP 地址转换为公有 IP 地址，允许多个设备共享一个公网 IP 访问互联网。

**关键特性：**
- 缓解 IPv4 地址不足
- 隐藏内部网络结构（安全）
- 最常见的是 NAPT/PAT（端口地址转换）""",
        "how": """**NAT 工作过程（以 PAT 为例）：**

1. 内部主机 192.168.1.100:12345 访问 8.8.8.8:80
2. 路由器 NAT 表记录映射：192.168.1.100:12345 → 203.0.113.1:54321
3. 路由器用公网 IP 203.0.113.1:54321 发送数据包
4. 响应返回到 203.0.113.1:54321
5. 路由器查 NAT 表，转换为 192.168.1.100:12345，转发给内部主机

**NAT 类型：**
- 静态 NAT：一对一映射（私有IP ↔ 公网IP）
- 动态 NAT：从地址池中动态分配
- PAT（NAPT）：多个私有IP共享一个公网IP（用端口区分）""",
        "header_fields": [
            {"field": "内部本地地址", "size": "可变", "desc": "内部主机的私有 IP 地址"},
            {"field": "内部全局地址", "size": "可变", "desc": "转换后的公网 IP 地址"},
            {"field": "外部本地地址", "size": "可变", "desc": "外部主机的 IP（从内部看）"},
            {"field": "外部全局地址", "size": "可变", "desc": "外部主机的实际 IP"},
        ],
        "example": """**NAT 表示例：**
```
# Cisco NAT 配置
ip nat inside source list 1 interface GigabitEthernet0/0 overload
access-list 1 permit 192.168.0.0 0.0.255.255

# NAT 转换表
Protocol  Inside Global     Inside Local      Outside Local     Outside Global
TCP       203.0.113.1:54321 192.168.1.100:12345 8.8.8.8:80       8.8.8.8:80
TCP       203.0.113.1:54322 192.168.1.101:12345 8.8.8.8:80       8.8.8.8:80
UDP       203.0.113.1:10001 192.168.1.100:68    8.8.8.8:53       8.8.8.8:53
```""",
        "use_cases": [
            "家庭/企业共享一个公网 IP 上网",
            "隐藏内部网络结构",
            "服务器发布（端口映射）",
        ],
        "related": ["IPv4", "TCP", "UDP"],
        "tips": [
            "NAT 破坏了端到端连接，影响 P2P 应用",
            "STUN/TURN/ICE 技术用于穿越 NAT（WebRTC 使用）",
            "NAT 类型：完全锥型、受限锥型、端口受限锥型、对称型",
            "IPv6 地址充足，理论上不需要 NAT",
            "运营商级 NAT（CGNAT）可能导致多人共享同一公网 IP",
        ],
    },

    "RARP": {
        "name": "RARP",
        "summary": "反向地址解析协议，通过 MAC 获取 IP（已被 DHCP 取代）",
        "what": """RARP（Reverse Address Resolution Protocol）是 ARP 的反向协议，用于通过已知的 MAC 地址获取对应的 IP 地址。它诞生于 1984 年（RFC 903），主要用于无盘工作站（Diskless Workstation）启动时获取自己的 IP 地址。

**历史背景：**
在早期网络中，有些工作站没有硬盘（无盘工作站），操作系统通过网络加载。这些工作站知道自己的 MAC 地址（烧录在网卡中），但不知道自己的 IP 地址。RARP 就是用来解决这个问题的。

**RARP 的局限性（为什么被淘汰）：**
1. 只能获取 IP 地址，不能获取子网掩码、网关、DNS 等信息
2. 需要在每个局域网都部署 RARP 服务器
3. 使用 MAC 地址作为标识，管理不方便
4. 不支持地址租约（永久分配，浪费 IP 地址）

**演进路线：**
RARP → BOOTP → DHCP
- BOOTP（Bootstrap Protocol）：解决了 RARP 的部分局限，支持跨路由器
- DHCP（Dynamic Host Configuration Protocol）：完全替代 BOOTP 和 RARP，支持动态分配、租约、丰富的配置选项""",
        "how": """**RARP 工作过程：**

1. **无盘工作站启动**：网卡加载，知道自己 MAC 地址（如 AA:BB:CC:DD:EE:FF）
2. **广播 RARP 请求**：
   - 发送 RARP Request 广播帧（EtherType 0x8035）
   - 内容："我是 MAC AA:BB:CC:DD:EE:FF，我的 IP 是什么？"
3. **RARP 服务器响应**：
   - 查找预先配置的 MAC-IP 映射表
   - 单播回复 RARP Reply："MAC AA:BB:CC:DD:EE:FF 的 IP 是 192.168.1.100"
4. **工作站配置 IP**：收到响应后，工作站配置自己的 IP 地址

**与 ARP 的对比：**
```
ARP:  "IP 192.168.1.100 的 MAC 地址是什么？" → 回答 MAC
RARP: "MAC AA:BB:CC:DD:EE:FF 的 IP 是什么？" → 回答 IP
```""",
        "header_fields": [
            {"field": "硬件类型 (Hardware Type)", "size": "2字节", "desc": "硬件类型：1=以太网"},
            {"field": "协议类型 (Protocol Type)", "size": "2字节", "desc": "协议类型：0x0800=IPv4"},
            {"field": "操作码 (Opcode)", "size": "2字节", "desc": "3=RARP Request（请求），4=RARP Reply（应答）"},
            {"field": "发送方 MAC", "size": "6字节", "desc": "请求者的 MAC 地址"},
            {"field": "目标 MAC", "size": "6字节", "desc": "请求时为自己的 MAC，应答时也是自己的 MAC"},
        ],
        "example": """**RARP 交互过程：**
```
# 无盘工作站启动，广播 RARP 请求
RARP Request:
  Opcode: 3 (Request)
  Sender MAC: AA:BB:CC:DD:EE:FF
  Sender IP:  0.0.0.0 (不知道)
  Target MAC: AA:BB:CC:DD:EE:FF
  Target IP:  0.0.0.0 (请求查询)

# RARP 服务器查找映射表后回复
RARP Reply:
  Opcode: 4 (Reply)
  Sender MAC: 11:22:33:44:55:66 (服务器)
  Sender IP:  192.168.1.1 (服务器)
  Target MAC: AA:BB:CC:DD:EE:FF (请求者)
  Target IP:  192.168.1.100 (分配的IP)
```

**对应的现代 DHCP 方案：**
```bash
# DHCP 能获取完整网络配置
$ dhclient eth0
# 输出:
#   IP: 192.168.1.100
#   子网掩码: 255.255.255.0
#   网关: 192.168.1.1
#   DNS: 8.8.8.8, 8.8.4.4
#   租约时间: 24小时
```""",
        "use_cases": [
            "无盘工作站启动时获取 IP 地址（已淘汰）",
            "嵌入式设备的初始网络配置（部分场景）",
        ],
        "related": ["ARP", "DHCP", "BOOTP"],
        "tips": [
            "RARP 已被 DHCP 完全取代，现代网络不再使用 RARP",
            "RARP 只能获取 IP 地址，DHCP 可以获取子网掩码、网关、DNS 等完整配置",
            "RARP 使用广播，不能跨越路由器；DHCP 通过 Relay Agent 可以跨路由器",
            "ARP 的 EtherType 是 0x0806，RARP 也是 0x0806（使用操作码区分）",
            "了解协议演进（RARP→BOOTP→DHCP）有助于理解网络技术的发展脉络",
        ],
    },

    "IGMP": {
        "name": "IGMP",
        "summary": "互联网组管理协议，管理 IP 组播组成员",
        "what": """IGMP（Internet Group Management Protocol）用于管理主机和路由器之间的 IP 组播组成员关系。主机通过 IGMP 告诉路由器它想接收哪些组播组的数据。

**关键特性：**
- 协议号 2
- 用于 IP 组播（224.0.0.0 - 239.255.255.255）
- 路由器定期查询组成员
- 主机主动报告加入/离开""",
        "how": """**IGMP 工作过程：**

1. **查询**：路由器定期发送 IGMP Query（目标 224.0.0.1，所有主机）
2. **报告**：主机收到查询后，发送 IGMP Report 声明自己在哪个组播组
3. **加入**：主机可以主动发送 Report 加入组播组
4. **离开**：主机发送 Leave 消息离开组播组（IGMPv2+）""",
        "header_fields": [
            {"field": "类型", "size": "1字节", "desc": "0x11=查询、0x16=报告v2、0x17=离开v2、0x22=报告v3"},
            {"field": "最大响应时间", "size": "1字节", "desc": "主机必须在此时间内响应"},
            {"field": "校验和", "size": "2字节", "desc": "IGMP 消息校验和"},
            {"field": "组地址", "size": "4字节", "desc": "组播组 IP 地址"},
        ],
        "example": """**IGMP 使用场景：**
```
# IPTV 使用组播传输电视频道
# 用户切换频道时，主机发送 IGMP 加入/离开

# 查看组播组成员
netstat -g
ip maddr show

# 典型组播地址
224.0.0.1 — 所有主机
224.0.0.2 — 所有路由器
224.0.0.5 — OSPF 所有路由器
224.0.0.6 — OSPF DR/BDR
```""",
        "use_cases": [
            "IPTV 组播传输",
            "视频会议",
            "实时数据分发",
            "OSPF/EIGRP 路由协议",
        ],
        "related": ["IPv4", "UDP"],
        "tips": [
            "IGMP 只在主机和第一跳路由器之间工作",
            "组播路由协议（PIM）负责在路由器之间转发组播数据",
            "IGMP Snooping 让交换机也能智能转发组播",
        ],
    },

    # ══════════════════════════════════════════════════════════════
    #  DATA LINK LAYER (OSI 2 / TCP/IP 1)
    # ══════════════════════════════════════════════════════════════

    "Ethernet": {
        "name": "Ethernet",
        "summary": "以太网，最常用的局域网技术",
        "what": """Ethernet（以太网）是当今最广泛使用的局域网技术标准（IEEE 802.3），定义了物理层和数据链路层的规范。

**关键特性：**
- 使用 MAC 地址进行物理寻址（48位）
- 使用 CSMA/CD 介质访问控制（现代交换式以太网已不需要）
- 支持 10Mbps / 100Mbps / 1Gbps / 10Gbps / 40Gbps / 100Gbps
- 帧长度：64-1518 字节""",
        "how": """**以太网帧传输过程：**

1. **封装帧**：将 IP 数据包加上帧头（目的MAC、源MAC、类型）和帧尾（FCS）
2. **介质访问**：使用 CSMA/CD 检测信道是否空闲
3. **发送**：将帧转换为电信号发送
4. **交换机转发**：根据目的 MAC 地址查表转发到正确端口
5. **接收**：目的主机接收帧，检查 MAC 地址和 FCS
6. **解封装**：去除帧头帧尾，将 IP 数据包交给网络层

**CSMA/CD（载波侦听多路访问/碰撞检测）：**
1. 先听后发（Carrier Sense）
2. 边发边听（Collision Detection）
3. 碰撞停止，随机退避后重发""",
        "header_fields": [
            {"field": "目的 MAC (Destination MAC)", "size": "6字节", "desc": "目标设备的 MAC 地址，FF:FF:FF:FF:FF:FF 为广播"},
            {"field": "源 MAC (Source MAC)", "size": "6字节", "desc": "发送设备的 MAC 地址"},
            {"field": "类型/长度 (EtherType/Length)", "size": "2字节", "desc": "≥0x0600 表示协议类型（0x0800=IPv4，0x0806=ARP）；<0x0600 表示数据长度"},
            {"field": "数据 (Payload)", "size": "46-1500字节", "desc": "上层协议数据，不足 46 字节需要填充"},
            {"field": "FCS (Frame Check Sequence)", "size": "4字节", "desc": "CRC-32 校验码，用于检测传输错误"},
        ],
        "example": """**以太网帧示例：**
```
目的 MAC: FF:FF:FF:FF:FF:FF (广播)
源 MAC:   00:1A:2B:3C:4D:5E
类型:     0x0800 (IPv4)
数据:     [IP 数据包]
FCS:      0x12345678

# 查看 MAC 地址
ip link show
ifconfig

# 交换机 MAC 地址表
show mac address-table
```""",
        "use_cases": [
            "局域网连接（家庭、办公室、数据中心）",
            "互联网接入的最后一公里",
            "服务器之间的高速互联",
        ],
        "related": ["Wi-Fi", "ARP", "VLAN", "STP"],
        "algorithms": [
            {
                "name": "二进制指数退避算法（Binary Exponential Backoff）",
                "type": "碰撞处理",
                "desc": "以太网发生碰撞后，发送方需要等待一个随机时间再重试。这个随机时间的范围随着碰撞次数的增加而指数级增大——碰撞越多，等待范围越大。这种设计可以快速适应网络拥塞：碰撞少时快速重试，碰撞多时大幅退让。",
                "steps": [
                    "第 n 次碰撞后（n ≤ 10），从 [0, 2^n - 1] 中随机选择一个数 k",
                    "等待 k × 51.2μs（51.2μs 是以太网的争用期/时隙时间）",
                    "如果 n > 10，仍然使用 2^10 = 1023 作为上限",
                    "如果 n > 15（16 次碰撞），放弃发送，报告错误",
                ],
                "example": """碰撞次数  随机范围        最大等待时间
第1次碰撞  [0, 1]         1 × 51.2μs = 51.2μs
第2次碰撞  [0, 3]         3 × 51.2μs = 153.6μs
第3次碰撞  [0, 7]         7 × 51.2μs = 358.4μs
第4次碰撞  [0, 15]        15 × 51.2μs = 768μs
第5次碰撞  [0, 31]        31 × 51.2μs = 1.59ms
...
第10次碰撞 [0, 1023]      1023 × 51.2μs = 52.4ms
第15次碰撞 [0, 1023]      1023 × 51.2μs = 52.4ms
第16次碰撞 → 放弃，报告错误

实际场景:
A 和 B 碰撞 → 各自随机等待
A 等 0 个时隙，B 等 1 个时隙 → A 先重发成功

如果网络很拥塞（连续碰撞）→ 等待范围指数增长 → 减少碰撞概率""",
            },
        ],
        "tips": [
            "以太网帧最小 64 字节（含帧头帧尾），最大 1518 字节",
            "MAC 地址 48 位，前 24 位是 OUI（厂商标识），后 24 位是设备编号",
            "交换式以太网每个端口是独立冲突域，不需要 CSMA/CD",
            "巨帧（Jumbo Frame）可以到 9000 字节，用于数据中心",
            "0x0800=IPv4，0x0806=ARP，0x86DD=IPv6",
            "二进制指数退避是经典的随机化算法，被很多协议借鉴",
        ],
    },

    "Wi-Fi": {
        "name": "Wi-Fi",
        "summary": "无线局域网，IEEE 802.11 标准",
        "what": """Wi-Fi 是基于 IEEE 802.11 标准的无线局域网技术，允许设备通过无线电波连接到网络。

**关键特性：**
- 工作在 2.4GHz 和 5GHz 频段（Wi-Fi 6E 增加 6GHz）
- 使用 CSMA/CA 介质访问控制（碰撞避免）
- 支持基础设施模式（AP）和 Ad-hoc 模式
- 最新标准：Wi-Fi 6（802.11ax）、Wi-Fi 7（802.11be）""",
        "how": """**Wi-Fi 连接过程：**

1. **扫描**：客户端扫描可用的 Wi-Fi 网络（主动/被动扫描）
2. **认证**：客户端向 AP 发送认证请求（Open 或 WPA2/WPA3）
3. **关联**：认证通过后，发送关联请求加入网络
4. **4次握手**（WPA2）：协商加密密钥
5. **数据传输**：使用 CSMA/CA 避免碰撞

**CSMA/CA（碰撞避免）：**
1. 检测信道是否空闲
2. 空闲则等待 DIFS 时间
3. 仍然空闲则发送
4. 使用 RTS/CTS 避免隐藏节点问题""",
        "header_fields": [
            {"field": "帧控制 (Frame Control)", "size": "2字节", "desc": "帧类型（管理/控制/数据）、子类型、标志位"},
            {"field": "持续时间 (Duration)", "size": "2字节", "desc": "信道占用时间"},
            {"field": "地址1-4", "size": "各6字节", "desc": "最多4个MAC地址：接收方、发送方、目的、源"},
            {"field": "序列控制", "size": "2字节", "desc": "序列号和分片号"},
            {"field": "帧体 (Frame Body)", "size": "可变", "desc": "实际数据"},
            {"field": "FCS", "size": "4字节", "desc": "CRC-32 校验"},
        ],
        "example": """**Wi-Fi 标准对比：**
```
标准        频段        最大速率      年份
802.11b    2.4GHz     11Mbps       1999
802.11g    2.4GHz     54Mbps       2003
802.11n    2.4/5GHz   600Mbps      2009
802.11ac   5GHz       6.9Gbps      2013
802.11ax   2.4/5/6GHz 9.6Gbps      2019 (Wi-Fi 6)
802.11be   2.4/5/6GHz 46Gbps       2024 (Wi-Fi 7)
```""",
        "use_cases": [
            "家庭/办公室无线网络",
            "公共场所热点",
            "物联网设备连接",
            "移动设备上网",
        ],
        "related": ["Ethernet", "MAC"],
        "algorithms": [
            {
                "name": "CSMA/CA 退避算法",
                "type": "信道访问",
                "desc": "Wi-Fi 无法在发送时检测碰撞（发送信号远强于接收信号），所以采用「避免碰撞」策略。CSMA/CA 通过侦听信道 + 随机退避的方式减少碰撞概率。与以太网的 CSMA/CD 不同，Wi-Fi 必须在发送前完成退避。",
                "steps": [
                    "1. 侦听信道是否空闲",
                    "2. 如果信道忙，等待直到信道空闲",
                    "3. 信道空闲后，等待 DIFS（分布式帧间间隔，SIFS < DIFS < EIFS）时间",
                    "4. 从 [0, CW-1] 中随机选择退避时间（CW 为争用窗口，初始 CWmin=15）",
                    "5. 每个空闲时隙退避计数器减 1",
                    "6. 如果退避期间信道变忙，冻结退避计数器",
                    "7. 信道再次空闲并等待 DIFS 后，继续倒计时",
                    "8. 退避计数器到 0 时发送数据",
                    "9. 如果未收到 ACK（碰撞），CW 翻倍（CW = CW × 2 + 1），重新退避",
                    "10. CW 达到 CWmax(1023) 后不再增长，重试达到上限后丢弃帧",
                ],
                "example": """Wi-Fi CSMA/CA 发送过程:

时间线:
t0: A 想发送数据，侦听信道 → 空闲
t1: 等待 DIFS 时间
t2: 随机退避 k=3 个时隙
t3: 退避 3→2→1→0，信道一直空闲
t4: 退避到 0，A 发送数据
t5: B 收到数据，等待 SIFS 后发送 ACK

碰撞后:
A 和 B 同时退避到 0 发送 → 碰撞（都没收到 ACK）
A: CW = 15→31，重新退避 k=random(0,31)
B: CW = 15→31，重新退避 k=random(0,31)

隐藏节点问题（RTS/CTS 解决）:
A ←→ B ←→ C (A、C 互不可见)
A 发送 RTS 给 B
B 广播 CTS（A 要发数据，其他人退避）
C 收到 CTS，设置 NAV（网络分配矢量），等待
A 发送数据给 B
```""",
            },
        ],
        "tips": [
            "Wi-Fi 使用 CSMA/CA（避免），以太网使用 CSMA/CD（检测）",
            "2.4GHz 穿墙好但干扰多，5GHz 速度快但穿墙差",
            "Wi-Fi 6 支持 OFDMA 和 MU-MIMO，提高多设备并发性能",
            "WPA3 比 WPA2 更安全，推荐使用",
            "隐藏 SSID 不能真正提高安全性（SSID 仍可被嗅探到）",
            "CW（争用窗口）指数退避与以太网的二进制指数退避思想一致",
        ],
    },

    "PPP": {
        "name": "PPP",
        "summary": "点对点协议，用于直接连接两台计算机",
        "what": """PPP（Point-to-Point Protocol）是用于在点对点链路上传输数据的数据链路层协议。广泛用于拨号上网、PPPoE 宽带接入和 VPN。

**关键特性：**
- 支持多种上层协议（通过 NCP 协商）
- 内置认证（PAP、CHAP）
- 支持链路质量监控
- 可以在多种物理层上运行""",
        "how": """**PPP 工作过程：**

1. **LCP（链路控制协议）**：建立、配置和测试数据链路
2. **认证**（可选）：PAP（明文密码）或 CHAP（挑战握手）
3. **NCP（网络控制协议）**：协商上层协议参数（如 IPCP 分配 IP 地址）
4. **数据传输**：封装并传输数据
5. **LCP 终止**：断开链路""",
        "header_fields": [
            {"field": "标志 (Flag)", "size": "1字节", "desc": "0x7E，帧开始和结束标志"},
            {"field": "地址 (Address)", "size": "1字节", "desc": "0xFF，广播地址（PPP 点对点无需寻址）"},
            {"field": "控制 (Control)", "size": "1字节", "desc": "0x03，表示无编号帧"},
            {"field": "协议 (Protocol)", "size": "2字节", "desc": "上层协议：0x0021(IP)、0xC021(LCP)、0xC023(PAP)"},
            {"field": "数据", "size": "可变", "desc": "上层协议数据"},
            {"field": "FCS", "size": "2字节", "desc": "CRC 校验"},
        ],
        "example": """**PPPoE 宽带拨号：**
```
# PPPoE = PPP + Ethernet
# 在以太网上运行 PPP 协议

# Windows 宽带连接
用户名: user@isp.com
密码: ********

# Linux PPPoE 拨号
pppd pty "pppoet eth0" user user@isp.com

# CHAP 认证过程：
# 1. 服务器发送 Challenge（随机数）
# 2. 客户端计算 MD5(Challenge + 密码) 发送 Response
# 3. 服务器验证 Response
```""",
        "use_cases": [
            "宽带拨号上网（PPPoE）",
            "串行链路通信",
            "VPN 隧道（PPTP、L2TP 内部使用 PPP）",
            "ISP 用户认证",
        ],
        "related": ["PPTP", "L2TP", "HDLC"],
        "tips": [
            "PPPoE 是在以太网上封装 PPP，常用于宽带拨号",
            "CHAP 比 PAP 安全，因为密码不直接传输",
            "PPP 的转义字符 0x7D 用于处理标志字符出现在数据中的情况",
            "MTU 默认 1500 字节，PPPoE 因为额外封装，MTU 为 1492",
        ],
    },

    "VLAN": {
        "name": "VLAN",
        "summary": "虚拟局域网，逻辑隔离广播域",
        "what": """VLAN（Virtual LAN）是在交换机上将物理网络划分为多个逻辑网络的技术。同一 VLAN 内的设备可以通信，不同 VLAN 之间需要路由器。

**关键特性：**
- IEEE 802.1Q 标准
- 在以太网帧中插入 4 字节 VLAN 标签
- 逻辑隔离广播域（不需要额外硬件）
- 支持跨交换机的 VLAN（Trunk）""",
        "how": """**VLAN 工作方式：**

1. **Access 端口**：连接终端设备，只属于一个 VLAN
2. **Trunk 端口**：连接交换机之间，承载多个 VLAN 的流量
3. **802.1Q 标签**：在帧中插入 VLAN ID，标识帧属于哪个 VLAN

**VLAN 间通信：**
- 需要三层设备（路由器或三层交换机）
- 使用 SVI（交换机虚拟接口）或子接口""",
        "header_fields": [
            {"field": "TPID", "size": "2字节", "desc": "标签协议标识，固定为 0x8100"},
            {"field": "优先级 (PCP)", "size": "3bit", "desc": "802.1p 优先级，0-7"},
            {"field": "DEI", "size": "1bit", "desc": "丢弃适用性指示"},
            {"field": "VLAN ID", "size": "12bit", "desc": "VLAN 编号，1-4094（0 和 4095 保留）"},
        ],
        "example": """**VLAN 配置（Cisco）：**
```
# 创建 VLAN
vlan 10
 name Sales
vlan 20
 name Engineering

# Access 端口
interface GigabitEthernet0/1
 switchport mode access
 switchport access vlan 10

# Trunk 端口
interface GigabitEthernet0/24
 switchport mode trunk
 switchport trunk allowed vlan 10,20

# 查看 VLAN
show vlan brief
```""",
        "use_cases": [
            "按部门隔离网络（财务、研发、访客）",
            "减少广播域大小，提高性能",
            "提高安全性（隔离敏感流量）",
            "灵活的网络管理（不改物理布线）",
        ],
        "related": ["Ethernet", "STP"],
        "tips": [
            "VLAN 1 是默认 VLAN，不建议用于用户流量",
            "本征 VLAN（Native VLAN）在 Trunk 上不打标签",
            "VLAN 跳跃攻击可以通过双标签攻击实现",
            "VLAN ID 范围 1-4094，实际可用约 4092 个",
        ],
    },

    "STP": {
        "name": "STP",
        "summary": "生成树协议，防止交换机环路",
        "what": """STP（Spanning Tree Protocol）是用于防止以太网交换机之间出现环路的协议。它通过逻辑上阻塞某些端口来消除环路，同时保留冗余链路作为备份。

**关键特性：**
- IEEE 802.1D 标准
- 选举一个根桥（Root Bridge）
- 阻塞冗余端口，消除环路
- 链路故障时自动激活备份链路""",
        "how": """**STP 工作过程：**

1. **选举根桥**：BID（Bridge ID）最小的交换机成为根桥
2. **选举根端口**：每个非根桥选择一个到根桥路径最优的端口
3. **选举指定端口**：每个网段选择一个到根桥路径最优的端口
4. **阻塞其他端口**：既不是根端口也不是指定端口的端口被阻塞

**端口状态：**
- Blocking → Listening → Learning → Forwarding
- 收敛时间约 30-50 秒""",
        "header_fields": [
            {"field": "协议 ID", "size": "2字节", "desc": "固定为 0"},
            {"field": "版本", "size": "1字节", "desc": "STP=0, RSTP=2"},
            {"field": "消息类型", "size": "1字节", "desc": "BPDU 类型：0x00(Configuration)、0x80(TCN)"},
            {"field": "标志", "size": "1字节", "desc": "TC(拓扑变化)、TCA(拓扑变化确认)"},
            {"field": "根 ID", "size": "8字节", "desc": "根桥的 BID"},
            {"field": "路径成本", "size": "4字节", "desc": "到根桥的路径开销"},
            {"field": "桥 ID", "size": "8字节", "desc": "发送 BPDU 的交换机的 BID"},
            {"field": "端口 ID", "size": "2字节", "desc": "发送端口的标识"},
        ],
        "example": """**STP 配置：**
```
# 设置根桥优先级
spanning-tree vlan 10 priority 4096

# 查看 STP 状态
show spanning-tree

# 输出示例：
# Root ID    Priority  4096
#            Address   001a.2b3c.4d5e
#            This bridge is the root
# Bridge ID  Priority  4096
# Interface  Role      Sts      Cost
# Gi0/1      Root      FWD      4
# Gi0/2      Desg      FWD      4
# Gi0/3      Altn      BLK      4
```""",
        "use_cases": [
            "防止交换机环路",
            "提供链路冗余和自动故障切换",
            "大型交换网络的可靠性保障",
        ],
        "related": ["Ethernet", "VLAN"],
        "algorithms": [
            {
                "name": "生成树算法（Spanning Tree Algorithm）",
                "type": "拓扑计算",
                "desc": "STP 的核心算法，通过选举根桥、计算最短路径、阻塞冗余端口三个步骤，在存在物理环路的网络中构建一棵无环的逻辑树。这棵树覆盖所有交换机，保证任意两点之间只有一条路径，从而消除广播风暴。",
                "steps": [
                    "1. 选举根桥（Root Bridge）：BID（Bridge ID = 优先级 + MAC 地址）最小的交换机成为根桥",
                    "2. 每个非根桥选举一个根端口（Root Port）：到根桥路径开销最小的端口",
                    "3. 每个网段选举一个指定端口（Designated Port）：到根桥路径开销最小的端口",
                    "4. 既不是根端口也不是指定端口的端口被阻塞（Blocking）",
                    "5. 阻塞端口不转发数据帧，但仍然接收 BPDU",
                    "6. 链路故障时，阻塞端口可以被激活（收敛时间 30-50 秒）",
                ],
                "example": """网络拓扑（3台交换机互联，有环路）:
       SW1 (BID=32768.AAAA)
      / | \\
     /  |  \\
    /   |   \\
SW2     |    SW3
(BID=   |   (BID=
32768.BBBB) 32768.CCCC)

步骤1: SW1 的 BID 最小 → 成为根桥
步骤2: SW2 的根端口 = 到 SW1 最近的端口
       SW3 的根端口 = 到 SW1 最近的端口
步骤3: SW2-SW3 之间的链路上:
       SW2 到根桥开销 < SW3 到根桥开销
       → SW2 的端口为指定端口，SW3 的端口被阻塞

结果: 逻辑上无环，SW2-SW3 之间的冗余链路被阻塞
     SW1 ←→ SW2 (活跃)
     SW1 ←→ SW3 (活跃)
     SW2 ←✕→ SW3 (阻塞，但保留作为备份)""",
            },
        ],
        "tips": [
            "STP 收敛慢（30-50秒），RSTP 收敛快（几秒）",
            "BID = 优先级(2字节) + MAC地址(6字节)，越小越优先",
            "路径成本：10M=100, 100M=19, 1G=4, 10G=2",
            "BPDU 每 2 秒发送一次，用于维持 STP 状态",
            "MSTP 支持多实例，不同 VLAN 可以有不同的生成树",
            "管理员通常将核心交换机的优先级设为最低，确保它成为根桥",
        ],
    },

    "HDLC": {
        "name": "HDLC",
        "summary": "高级数据链路控制，面向比特的同步数据链路协议",
        "what": """HDLC（High-level Data Link Control）是 ISO 开发的面向比特的数据链路层协议（ISO 13239），用于点对点和多点链路上的可靠数据传输。它是许多数据链路协议的基础——PPP 从 HDLC 演化而来，Cisco 路由器的串行链路默认使用 HDLC 的私有变体。

**形象理解：**
HDLC 就像一个严格的快递包装规范——每个包裹（帧）都必须有统一的包装格式：开头标签（Flag）→ 收件人（Address）→ 包裹类型（Control）→ 实际货物（Data）→ 校验码（FCS）→ 结尾标签（Flag）。接收方按照同样的规范拆包。

**面向比特 vs 面向字符：**
- 面向比特（HDLC）：数据可以是任意比特流，使用标志位 0x7E 定界
- 面向字符（如早期的 BSC）：数据只能是特定字符集，使用控制字符定界
- 面向比特的协议更灵活，可以传输任意二进制数据

**HDLC 的三种工作模式：**
- **正常响应模式（NRM）**：主站控制，从站只能响应（多点链路）
- **异步响应模式（ARM）**：从站可以主动发送（多点链路）
- **异步平衡模式（ABM）**：双方平等，都可以主动发送（点对点，最常用）""",
        "how": """**HDLC 帧类型和作用：**

1. **信息帧（I帧，Information）**：
   - 传输上层数据
   - 包含发送序列号 N(S) 和接收序列号 N(R)
   - 支持滑动窗口流量控制和确认重传

2. **监控帧（S帧，Supervisory）**：
   - RR（Receive Ready）：确认收到，准备接收下一帧
   - RNR（Receive Not Ready）：确认收到，但暂不接收
   - REJ（Reject）：请求重传从 N(R) 开始的所有帧
   - SREJ（Selective Reject）：只请求重传指定的帧

3. **无编号帧（U帧，Unnumbered）**：
   - SABM（Set Asynchronous Balanced Mode）：建立连接
   - DISC（Disconnect）：断开连接
   - UA（Unnumbered Acknowledge）：确认
   - FRMR（Frame Reject）：帧拒绝

**HDLC 转义机制（位填充）：**
当数据中出现 0x7E（01111110）时，发送方在第 5 个 1 后插入一个 0，接收方检测到 5 个连续的 1 后删除后面的 0。""",
        "header_fields": [
            {"field": "标志 (Flag)", "size": "1字节", "desc": "固定值 0x7E（01111110），标识帧的开始和结束"},
            {"field": "地址 (Address)", "size": "1字节", "desc": "接收方地址。点对点链路通常为 0xFF（广播）。多点链路标识从站地址"},
            {"field": "控制 (Control)", "size": "1-2字节", "desc": "帧类型标识：I帧（含序列号）、S帧（监控）、U帧（控制命令）"},
            {"field": "数据 (Payload)", "size": "可变", "desc": "上层协议数据（仅 I帧 有数据）"},
            {"field": "FCS (Frame Check Sequence)", "size": "2或4字节", "desc": "CRC-16 或 CRC-32 校验码，用于检测传输错误"},
        ],
        "example": """**HDLC 帧结构图示：**
```
Flag    Address  Control  Data      FCS     Flag
0x7E    0xFF     0x00     [...]     CRC16   0x7E
1字节   1字节    1-2字节  可变      2字节   1字节

# Cisco 路由器串行接口配置
Router(config)# interface Serial0/0
Router(config-if)# encapsulation hdlc
Router(config-if)# ip address 10.0.0.1 255.255.255.252

# 查看接口封装类型
Router# show interface Serial0/0
  Encapsulation HDLC, crc 16, loopback not set
```

**HDLC vs PPP 对比：**
```
特性          HDLC              PPP
标准          ISO 13239         RFC 1661
厂商兼容      Cisco 私有实现     开放标准
认证          不支持            支持 PAP/CHAP
多协议支持    不支持            支持（通过 NCP）
典型用途      Cisco 点对点串行链路  跨厂商串行链路、PPPoE
开销          小（6字节头部）    稍大（8字节头部+认证）
```""",
        "use_cases": [
            "Cisco 路由器之间的串行链路（默认封装）",
            "专线连接（T1/E1 等）",
            "广域网点对点连接",
            "作为 PPP 的基础协议理解",
        ],
        "related": ["PPP", "Ethernet", "STP"],
        "tips": [
            "Cisco 路由器串行接口默认封装 HDLC，不同厂商的 HDLC 不兼容——跨厂商链路用 PPP",
            "HDLC 的标志字符 0x7E 出现在数据中时需要位填充（在第 5 个 1 后插入 0）",
            "HDLC 是 PPP 的前身，理解 HDLC 有助于理解 PPP 的设计",
            "Cisco 的 HDLC 帧在标准 HDLC 基础上增加了 2 字节的协议类型字段",
            "HDLC 的 FCS 可以是 16 位或 32 位，Cisco 默认使用 16 位 CRC",
        ],
    },

    "MAC": {
        "name": "MAC",
        "summary": "媒体访问控制，解决「谁先发」的问题",
        "what": """MAC（Media Access Control，媒体访问控制）是数据链路层的下半部分（LLC/MAC 子层），核心任务是解决一个关键问题：**当多个设备共享同一条通信线路时，谁先发数据？**

**形象理解：**
想象一个会议室里有多个人同时想发言——如果没有规则，大家同时说话就会互相干扰（碰撞）。MAC 协议就是这个「发言规则」：
- CSMA/CD 像是「先听后说，碰撞了就停下来等一会儿再说」（以太网有线）
- CSMA/CA 像是「先举手示意，等主持人允许后再发言」（Wi-Fi 无线）
- 令牌传递像是「只有拿到话筒的人才能发言」（令牌环，已淘汰）

**MAC 地址 vs MAC 协议：**
- MAC 地址：网卡的物理地址（48位，如 AA:BB:CC:DD:EE:FF），用于标识设备
- MAC 协议：控制设备如何共享通信介质的规则
- 两者都叫 MAC，但含义不同！""",
        "how": """**CSMA/CD（有线以太网）——先听后发，碰撞停止：**

1. **载波侦听（Carrier Sense）**：发送前先检测线路上是否有信号
2. **多路访问（Multiple Access）**：多个设备共享同一条线路
3. **碰撞检测（Collision Detection）**：边发送边检测，如果发现信号异常（碰撞）
4. **碰撞处理**：
   - 立即停止发送
   - 发送 32 位 JAM 信号（通知所有设备发生了碰撞）
   - 使用二进制指数退避算法等待随机时间
   - 等待时间 = 随机数 × 51.2μs（碰撞次数越多，随机范围越大）
5. **重试**：等待结束后重新开始步骤 1
6. **放弃**：16 次碰撞后放弃发送，报告错误

**CSMA/CA（无线 Wi-Fi）——先听后发，避免碰撞：**

无线网络无法在发送时检测碰撞（发送信号远强于接收信号），所以采用「避免」策略：

1. **侦听信道**：检测无线信道是否空闲
2. **等待 DIFS**：空闲后等待 DIFS（分布式帧间间隔）时间
3. **随机退避**：仍然空闲，进入随机退避（从 0 到 CW 的随机时间）
4. **发送**：退避结束后发送数据
5. **确认**：接收方发送 ACK 确认收到
6. **RTS/CTS（可选）**：解决隐藏节点问题——A 和 C 都能和 B 通信，但 A、C 互不可见""",
        "header_fields": [
            {"field": "退避算法 (Backoff)", "size": "可变", "desc": "二进制指数退避：第 n 次碰撞，从 [0, 2^n - 1] 中随机选择等待时间"},
            {"field": "碰撞检测 (CD)", "size": "-", "desc": "CSMA/CD 在发送时检测信号强度变化来判断碰撞"},
            {"field": "信道侦听 (CS)", "size": "-", "desc": "发送前检测载波信号，判断信道是否空闲"},
            {"field": "DIFS/EIFS", "size": "可变", "desc": "帧间间隔：DIFS（正常）、EIFS（错误后延长等待）"},
            {"field": "RTS/CTS", "size": "可变", "desc": "请求发送/清除发送，用于解决隐藏节点问题"},
        ],
        "example": """**碰撞域和广播域对比：**
```
设备类型        碰撞域        广播域
集线器(Hub)    所有端口共享1个  所有端口共享1个
交换机(Switch) 每端口独立1个   所有端口共享1个
路由器(Router) 每端口独立1个   每端口独立1个

# 碰撞域 = 同一时刻只能有一个设备发送的范围
# 广播域 = 广播帧能到达的范围
```

**CSMA/CD 碰撞处理示例：**
```
时间线:
T1: A 开始发送 →
T2: B 也开始发送 → （碰撞发生！）
T3: A 和 B 检测到碰撞，停止发送
T4: A 和 B 各发送 JAM 信号
T5: A 随机等待 2 个时间槽（碰撞次数=1）
T6: B 随机等待 5 个时间槽（碰撞次数=1）
T7: A 先开始重发 →
T8: A 发送完成
T9: B 开始发送 →
```

**Wi-Fi 隐藏节点问题：**
```
A ←----→ B ←----→ C
(A 能听到 B，C 也能听到 B，但 A 和 C 互不可见)

没有 RTS/CTS 时：A 和 C 可能同时向 B 发送 → 碰撞
使用 RTS/CTS 时：
1. A 发送 RTS 给 B
2. B 广播 CTS："A 要和我说话，其他人等等"
3. C 收到 CTS，知道要等待
4. A 发送数据给 B
```""",
        "use_cases": [
            "有线局域网的介质访问控制（以太网 CSMA/CD）",
            "无线局域网的信道管理（Wi-Fi CSMA/CA）",
            "工业总线网络的通信协调",
            "物联网设备的无线通信管理",
        ],
        "related": ["Ethernet", "Wi-Fi", "VLAN"],
        "tips": [
            "现代交换式以太网工作在全双工模式，不需要 CSMA/CD（交换机每端口独立）",
            "CSMA/CD 只在半双工集线器（Hub）环境中才真正工作",
            "Wi-Fi 的 CSMA/CA 不能完全避免碰撞，只是减少碰撞概率",
            "隐藏节点问题是无线网络碰撞的主要原因，RTS/CTS 机制可以缓解",
            "二进制指数退避：碰撞次数越多，等待时间范围越大，减少再次碰撞的概率",
            "以太网最小帧 64 字节是为了保证碰撞检测的正确性（帧传输时间 ≥ 往返时延）",
        ],
    },

    # ══════════════════════════════════════════════════════════════
    #  PHYSICAL LAYER (OSI 1)
    # ══════════════════════════════════════════════════════════════

    "RS-232": {
        "name": "RS-232",
        "summary": "串行通信标准，定义电气特性和连接器",
        "what": """RS-232 是最古老的串行通信标准之一，定义了数据终端设备（DTE）和数据通信设备（DCE）之间的接口。常见于串口（COM口）通信。

**关键特性：**
- 使用单端信号（电压差表示0和1）
- 最大传输距离约 15 米
- 传输速率较低（最高 115200 bps）
- 使用 DB-9 或 DB-25 连接器""",
        "how": """**RS-232 信号线：**
- TXD/RXD：数据收发
- RTS/CTS：硬件流控
- DTR/DSR：设备就绪信号
- GND：信号地

**通信过程：**
1. 双方通过 DTR/DSR 握手确认就绪
2. 发送方通过 TXD 发送数据
3. 接收方通过 RXD 接收数据
4. RTS/CTS 控制数据流（防止溢出）""",
        "header_fields": [
            {"field": "TXD", "size": "-", "desc": "发送数据线"},
            {"field": "RXD", "size": "-", "desc": "接收数据线"},
            {"field": "RTS", "size": "-", "desc": "请求发送（流控）"},
            {"field": "CTS", "size": "-", "desc": "清除发送（流控）"},
            {"field": "DTR", "size": "-", "desc": "数据终端就绪"},
            {"field": "DSR", "size": "-", "desc": "数据设备就绪"},
        ],
        "example": """**串口通信参数：**
```
波特率: 9600/115200
数据位: 8
停止位: 1
校验位: None
流控: None/RTS-CTS

# Linux 查看串口
ls /dev/ttyS*
ls /dev/ttyUSB*

# 使用 minicom 连接
minicom -D /dev/ttyUSB0 -b 115200
```""",
        "use_cases": [
            "嵌入式设备调试（串口控制台）",
            "工业控制设备通信",
            "路由器/交换机控制台配置",
        ],
        "related": ["USB"],
        "tips": [
            "RS-232 是负逻辑：-3V~-15V 表示 1，+3V~+15V 表示 0",
            "现代计算机已没有串口，使用 USB 转串口适配器",
            "常见参数组合：9600 8N1、115200 8N1",
        ],
    },

    "DSL": {
        "name": "DSL",
        "summary": "数字用户线路，利用电话线传输数据",
        "what": """DSL（Digital Subscriber Line）是一种利用现有电话线提供高速互联网接入的技术。最常见的是 ADSL（非对称DSL）。

**关键特性：**
- 利用电话线的高频段传输数据
- 可以同时打电话和上网（语音和数据使用不同频段）
- 下行和上行速率不同（ADSL：下行快、上行慢）
- 传输距离有限（通常 3-5 公里）""",
        "how": """**ADSL 频段划分：**
- 0-4 kHz：语音通话
- 25 kHz - 138 kHz：上行数据
- 138 kHz - 1.1 MHz：下行数据

**信号调制：**
- 使用 DMT（离散多音频调制）
- 将频段分为 256 个子载波
- 每个子载波使用 QAM 调制""",
        "header_fields": [
            {"field": "频段划分", "size": "-", "desc": "语音(0-4kHz)、上行(25-138kHz)、下行(138kHz-1.1MHz)"},
            {"field": "调制方式", "size": "-", "desc": "DMT（离散多音频调制）"},
            {"field": "速率", "size": "-", "desc": "ADSL: 下行8Mbps/上行1Mbps，VDSL2: 下行100Mbps"},
        ],
        "example": """**DSL 技术对比：**
```
技术      下行速率     上行速率     距离
ADSL      8Mbps       1Mbps       5km
ADSL2+    24Mbps      3.5Mbps     3km
VDSL      52Mbps      16Mbps      1.5km
VDSL2     100Mbps     100Mbps     300m
```""",
        "use_cases": [
            "家庭宽带接入",
            "电话线互联网接入",
        ],
        "related": ["Ethernet"],
        "tips": [
            "ADSL 的 A 代表 Asymmetric（非对称），上下行速率不同",
            "距离越远，速率越低",
            "DSL 已逐渐被光纤（FTTH）取代",
        ],
    },

    "SONET/SDH": {
        "name": "SONET/SDH",
        "summary": "同步光纤网络，高速光纤传输标准",
        "what": """SONET（Synchronous Optical Network，美国标准）/ SDH（Synchronous Digital Hierarchy，国际标准）是光纤传输的技术标准，用于骨干网络的高速数据传输。

**关键特性：**
- 同步传输，所有设备使用统一时钟
- 支持多路复用（将低速信号复用到高速信号）
- 自愈环保护（故障时自动切换路径）
- 基础速率：SONET OC-1 = 51.84 Mbps"""
,
        "how": """**SONET/SDH 速率等级：**
```
SONET     SDH         速率
OC-1      STM-1       51.84 Mbps
OC-3      STM-4       155.52 Mbps
OC-12     STM-16      622.08 Mbps
OC-48     STM-64      2.488 Gbps
OC-192    STM-256     9.953 Gbps
OC-768    STM-1024    39.813 Gbps
```""",
        "header_fields": [
            {"field": "帧结构", "size": "810字节/帧", "desc": "9行×90列，每帧125μs"},
            {"field": "传输速率等级", "size": "-", "desc": "OC-N，N 为倍数"},
            {"field": "同步方式", "size": "-", "desc": "全网统一时钟同步"},
        ],
        "example": """**SONET 自愈环：**
```
双向线路保护环（BLSR）：
正常时：工作环承载业务
故障时：自动切换到保护环
切换时间 < 50ms

# 现代替代：OTN（光传送网）和 DWDM
```""",
        "use_cases": [
            "电信骨干网络",
            "城域网传输",
            "跨洋海缆",
        ],
        "related": ["Ethernet"],
        "tips": [
            "SONET/SDH 正在被 OTN 和以太网取代",
            "SDH 的基础帧是 STM-1（155.52 Mbps）",
            "SONET 使用 STS（电信号）和 OC（光信号）表示",
        ],
    },

    "USB": {
        "name": "USB",
        "summary": "通用串行总线，即插即用的设备连接标准",
        "what": """USB（Universal Serial Bus，通用串行总线）是当今最广泛使用的设备连接标准，用于连接计算机与外部设备。从 1996 年的 USB 1.0 到现在的 USB4，USB 已经成为所有电子设备的通用接口。

**形象理解：**
USB 就像一个标准化的「万能插头」——不管是键盘、鼠标、U盘、手机还是显示器，都可以通过 USB 接口连接。它不仅传输数据，还能供电（给设备充电）。主从架构意味着计算机（Host）是「老板」，外设（Device）是「员工」，老板决定什么时候通信。

**关键特性：**
- **即插即用（Plug and Play）**：插入设备后系统自动识别和加载驱动
- **热插拔（Hot Swapping）**：可以在开机状态下插拔设备
- **供电能力**：USB 可以为外设供电（5V），不需要额外电源
- **主从架构**：Host（主机）控制所有通信，Device（设备）只能响应
- **多设备共享**：通过 USB Hub 可以扩展端口，一个 Host 最多连接 127 个设备

**USB 版本演进：**
- USB 1.0（1996）：12 Mbps，低速/全速
- USB 2.0（2000）：480 Mbps，高速
- USB 3.0（2008）：5 Gbps，超高速
- USB 3.1（2013）：10 Gbps
- USB 3.2（2017）：20 Gbps
- USB4（2019）：40 Gbps，基于 Thunderbolt 3""",
        "how": """**USB 通信过程：**

1. **设备插入**：物理连接建立，Host 检测到电平变化
2. **枚举（Enumeration）**：
   - Host 复位设备
   - 读取设备描述符（厂商ID、产品ID、设备类型等）
   - 分配唯一地址（1-127）
   - 加载对应的设备驱动程序
3. **通信**：Host 按照四种传输类型与设备交换数据
4. **设备移除**：Host 检测到设备断开，释放资源

**四种 USB 传输类型：**
- **控制传输（Control）**：设备枚举和配置，必须有，最可靠
- **批量传输（Bulk）**：大文件传输（如 U盘），不保证实时性，保证正确性
- **中断传输（Interrupt）**：定期查询设备状态（如键盘按键），保证延迟
- **等时传输（Isochronous）**：实时数据流（如摄像头视频），不保证正确性，保证带宽

**USB 数据包结构：**
```
令牌包（Token）→ 数据包（Data）→ 握手包（Handshake）
Host 发送        双方传输         接收方确认
```""",
        "header_fields": [
            {"field": "信号线 (USB 2.0)", "size": "4线", "desc": "D+/D-（差分数据）、VBUS（5V供电）、GND（地）"},
            {"field": "信号线 (USB 3.0)", "size": "9线", "desc": "增加 TX+/TX-、RX+/RX-（全双工超高速数据）"},
            {"field": "供电能力", "size": "-", "desc": "USB 2.0: 500mA，USB 3.0: 900mA，USB-C PD: 最高 240W（48V/5A）"},
            {"field": "传输速率", "size": "-", "desc": "USB 2.0: 480Mbps，USB 3.0: 5Gbps，USB4: 40Gbps"},
            {"field": "设备地址", "size": "7bit", "desc": "Host 分配给每个设备的唯一地址（1-127）"},
            {"field": "端点 (Endpoint)", "size": "4bit", "desc": "设备上的逻辑通信端点，Endpoint 0 用于控制传输"},
        ],
        "example": """**USB 版本和接口对比：**
```
版本        速率        接口颜色    接口类型
USB 1.0    12 Mbps     白色       Type-A/B
USB 2.0    480 Mbps    黑色       Type-A/B/Mini/Micro
USB 3.0    5 Gbps      蓝色       Type-A/B/Type-C
USB 3.1    10 Gbps     蓝色/红色  Type-C
USB 3.2    20 Gbps     -          Type-C
USB4       40 Gbps     -          Type-C（仅）
```

**USB 设备枚举过程（Linux dmesg）：**
```
[12345.678] usb 1-1: new high-speed USB device number 5 using xhci_hcd
[12345.789] usb 1-1: New USB device found, idVendor=0781, idProduct=5567
[12345.789] usb 1-1: Product: Cruzer Blade
[12345.789] usb 1-1: Manufacturer: SanDisk
[12345.890] usb-storage 1-1:1.0: USB Mass Storage device detected
[12345.900] scsi host3: usb-storage 1-1:1.0
[12346.900] sdb: sdb1    ← 识别为存储设备，分配盘符
```

**USB-C 的强大之处：**
```
USB-C 接口支持多种协议：
- USB 2.0/3.0/3.1/3.2/4 数据传输
- USB PD 供电（最高 240W）
- DisplayPort Alt Mode（视频输出）
- Thunderbolt 3/4（40Gbps）
- HDMI Alt Mode（通过适配器）
```""",
        "use_cases": [
            "外设连接（键盘、鼠标、打印机、扫描仪）",
            "数据存储（U盘、移动硬盘、SD卡读卡器）",
            "手机充电和数据传输",
            "视频输出（USB-C Alt Mode 连接显示器）",
            "工业设备通信和调试",
            "物联网设备固件更新",
        ],
        "related": ["RS-232", "Thunderbolt"],
        "tips": [
            "USB 是主从架构——设备之间不能直接通信，必须通过 Host 中转",
            "USB-C 支持正反插，是未来的统一接口方向",
            "USB PD（Power Delivery）3.1 支持最高 240W 供电（48V/5A），可以给笔记本充电",
            "USB 3.0 的蓝色接口和 USB 2.0 的黑色接口可以通过颜色区分",
            "Thunderbolt 3/4 使用 USB-C 物理接口，但协议不同，需要认证线缆",
            "USB Hub 会分配带宽——多个设备共享同一个 Hub 的总带宽",
        ],
    },

    "Bluetooth": {
        "name": "Bluetooth",
        "summary": "蓝牙，短距离低功耗无线通信技术",
        "what": """Bluetooth（蓝牙）是一种短距离无线通信技术标准，由爱立信公司于 1994 年发明，以 10 世纪丹麦国王 Harald Bluetooth 命名。它工作在 2.4GHz ISM 频段，使用跳频扩频（FHSS）技术抗干扰。

**形象理解：**
蓝牙就像一个小型无线对讲机网络——不需要路由器（AP），设备之间直接对话。它特别适合「个人空间」内的设备连接（耳机、手表、键盘等），特点是低功耗、低成本、短距离。

**经典蓝牙 vs 低功耗蓝牙（BLE）：**
- **经典蓝牙（BR/EDR）**：适合持续数据流（音频传输、文件传输），功耗较高
- **BLE（Bluetooth Low Energy）**：适合间歇性小数据传输（传感器数据、通知），功耗极低（纽扣电池可用数年）
- 两者是不同的技术，不能互操作

**蓝牙的关键特性：**
- 工作在 2.4GHz ISM 频段（2402-2480 MHz）
- 使用跳频扩频（FHSS）：在 79 个频道间每秒跳 1600 次，抗干扰
- 支持点对点和一对多通信（微微网 Piconet）
- 功耗低，适合电池供电设备
- 传输距离：Class 2 约 10 米，Class 1 约 100 米""",
        "how": """**蓝牙连接建立过程：**

1. **查询（Inquiry）**：
   - 发送方广播查询请求
   - 周围设备响应自己的地址和时钟信息

2. **寻呼（Page）**：
   - 发送方根据目标设备地址发起连接
   - 目标设备响应确认

3. **配对（Pairing）**：
   - 交换安全信息（PIN 码或 Secure Simple Pairing）
   - 生成链路密钥用于后续加密

4. **连接建立**：
   - 主设备（Master）分配时隙给从设备（Slave）
   - 建立 ACL（异步）或 SCO（同步）链路

5. **数据传输**：
   - ACL 链路：异步数据传输（文件、控制命令）
   - SCO 链路：同步实时传输（语音通话）

**微微网（Piconet）：**
- 1 个主设备 + 最多 7 个活跃从设备
- 主设备控制时钟和跳频序列
- 多个微微网可以组成散射网（Scatternet）

**BLE 工作过程（简化）：**
1. 广播：设备定期发送广播包（包含设备名称和服务UUID）
2. 扫描：手机等设备扫描周围的广播
3. 连接：发起连接，协商参数
4. 通信：通过 GATT（通用属性配置文件）读写数据""",
        "header_fields": [
            {"field": "频段", "size": "-", "desc": "2.4 GHz ISM 频段（2402-2480 MHz），79 个频道"},
            {"field": "跳频", "size": "-", "desc": "每秒跳 1600 次（经典蓝牙），BLE 使用 3 个广播频道"},
            {"field": "功率等级", "size": "-", "desc": "Class 1: 100mW/100m, Class 2: 2.5mW/10m, Class 3: 1mW/1m"},
            {"field": "数据包", "size": "可变", "desc": "接入码(72bit) + 包头(54bit) + 有效载荷(0-2745bit)"},
            {"field": "调制方式", "size": "-", "desc": "经典: GFSK/π/4-DQPSK/8DPSK, BLE: GFSK"},
        ],
        "example": """**蓝牙实际使用：**
```bash
# Linux 蓝牙管理（bluetoothctl）
$ bluetoothctl
[bluetooth]# scan on                    # 扫描附近设备
[bluetooth]# devices                    # 列出发现的设备
[bluetooth]# pair AA:BB:CC:DD:EE:FF    # 配对设备
[bluetooth]# connect AA:BB:CC:DD:EE:FF # 连接设备
[bluetooth]# info AA:BB:CC:DD:EE:FF    # 查看设备信息
[bluetooth]# trust AA:BB:CC:DD:EE:FF   # 设为信任设备

# 查看蓝牙适配器信息
$ hciconfig -a

# 蓝牙音频协议栈
A2DP (Advanced Audio Distribution)  → 高品质音乐传输
HFP (Hands-Free Profile)           → 免提通话
AVRCP (Audio/Video Remote Control)  → 音量/播放控制

# BLE 相关
BLE (Bluetooth Low Energy)  → 物联网设备、传感器
GATT (Generic Attribute)    → BLE 数据读写协议
```

**蓝牙版本演进：**
```
版本     年份    速率       特性
1.0     1999    721Kbps   基础速率
2.0     2004    3Mbps     EDR（增强速率）
3.0     2009    24Mbps    HS（借助 Wi-Fi 高速通道）
4.0     2010    1Mbps     BLE（低功耗蓝牙）
5.0     2016    2Mbps     更远距离、更大广播包
5.2     2020    2Mbps     LE Audio、Auracast
5.3     2021    2Mbps     更稳定、更低延迟
```""",
        "use_cases": [
            "无线耳机/音箱（A2DP 高品质音频）",
            "无线键盘/鼠标（HID 协议）",
            "智能手表/手环（BLE 低功耗通信）",
            "物联网设备（温度传感器、智能灯泡等）",
            "手机文件传输（OPP 协议）",
            "车载免提通话（HFP 协议）",
            "室内定位（BLE Beacon）",
        ],
        "related": ["Wi-Fi", "IEEE 802.15"],
        "tips": [
            "蓝牙和 Wi-Fi 都在 2.4GHz 频段，同时使用可能互相干扰",
            "BLE（低功耗蓝牙）和经典蓝牙是不同的技术，不能互操作——购买设备时要注意",
            "蓝牙 5.0 的传输距离理论可达 300 米（开阔环境），实际通常 10-50 米",
            "配对时的 PIN 码用于初始认证，现代设备多用 Secure Simple Pairing（无需输入 PIN）",
            "蓝牙耳机的音质取决于编码格式：SBC（基础）< AAC < aptX < LDAC（最好）",
            "BLE 的广播模式可以实现室内定位（iBeacon/Eddystone），精度约 1-3 米",
        ],
    },

    "Ethernet PHY": {
        "name": "Ethernet PHY",
        "summary": "以太网物理层标准，定义电气和信号规范",
        "what": """以太网物理层定义了不同传输介质和速率的电气、信号和接口规范。

**关键特性：**
- 10BASE-T：10Mbps，双绞线
- 100BASE-TX：100Mbps，5类双绞线
- 1000BASE-T：1Gbps，5e类双绞线
- 10GBASE-T：10Gbps，6a类双绞线""",
        "how": """**信号编码方式：**
- 曼彻斯特编码：10BASE-T 使用（每个比特周期中间有跳变）
- 4B/5B + MLT-3：100BASE-TX 使用
- PAM-5：1000BASE-T 使用
- 40GBASE-SR4：多模光纤，4通道×10G""",
        "header_fields": [
            {"field": "信号编码", "size": "-", "desc": "曼彻斯特/4B5B/PAM-5 等"},
            {"field": "传输速率", "size": "-", "desc": "10M/100M/1G/10G/40G/100G"},
            {"field": "最大距离", "size": "-", "desc": "双绞线100m，光纤可达数十km"},
        ],
        "example": """**以太网物理层标准：**
```
标准          速率        介质              距离
10BASE-T     10Mbps     3类双绞线          100m
100BASE-TX   100Mbps    5类双绞线          100m
1000BASE-T   1Gbps      5e类双绞线         100m
10GBASE-T    10Gbps     6a类双绞线         100m
1000BASE-SX  1Gbps      多模光纤           550m
1000BASE-LX  1Gbps      单模光纤           10km
```""",
        "use_cases": [
            "局域网布线",
            "数据中心互联",
        ],
        "related": ["Ethernet"],
        "tips": [
            "100 米是以太网双绞线的标准最大传输距离",
            "光纤适合长距离传输，双绞线适合短距离",
            "Auto-MDI/MDIX 让设备可以自动识别直连线和交叉线",
        ],
    },

    # ══════════════════════════════════════════════════════════════
    #  ADDITIONAL PROTOCOLS
    # ══════════════════════════════════════════════════════════════

    "IP": {
        "name": "IP",
        "summary": "互联网协议，网络层核心协议，负责数据包的寻址和路由",
        "what": """IP（Internet Protocol）是整个互联网的基石协议，工作在网络层（OSI 第3层），负责将数据包从源主机送到目的主机。

**形象理解：**
把 IP 想象成邮政系统——你写好信（数据），贴上收件人地址（目的 IP）和发件人地址（源 IP），邮局（路由器）根据地址一层层转发，最终送到目的地。IP 不保证信一定能到（不可靠），也不保证按顺序到（无连接），这些可靠性由上层的 TCP 来保证。

**IP 协议族包含两个版本：**
- **IPv4**：32 位地址，约 43 亿个地址，当前主流
- **IPv6**：128 位地址，地址几乎无限，是未来方向

**核心职责：**
- **寻址**：为每个设备分配唯一的 IP 地址
- **路由**：路由器根据路由表决定数据包的转发路径
- **分片与重组**：当数据包超过链路 MTU 时分片传输
- **TTL 控制**：防止数据包在网络中无限循环""",
        "how": """**IP 数据传输全流程：**

1. **应用层产生数据**：比如浏览器生成 HTTP 请求
2. **传输层封装**：TCP 添加端口号等信息，形成 TCP 段
3. **网络层封装（IP 层）**：
   - 添加 IP 头部：源 IP、目的 IP、TTL、协议号等
   - 形成 IP 数据包
4. **路由查找**：
   - 如果目的 IP 在本地网络，直接发送
   - 如果不在本地网络，发送给默认网关
   - 路由器逐跳查找路由表，转发到下一跳
5. **数据链路层封装**：添加帧头（MAC 地址）和帧尾
6. **物理层传输**：转换为电信号/光信号发送
7. **逐跳转发**：每个路由器将 TTL 减 1，重新封装帧头，转发
8. **到达目的主机**：逐层解封装，最终交给应用层

**IP 地址结构（IPv4）：**
- 32 位，分为 4 个字节，用点分十进制表示
- 例如：192.168.1.100 = 11000000.10101000.00000001.01100100
- 由网络号 + 主机号组成（通过子网掩码区分）

**子网掩码示例：**
- 255.255.255.0（/24）：前 24 位是网络号，后 8 位是主机号
- 192.168.1.100/24 表示 192.168.1.0 网络中的第 100 台主机""",
        "header_fields": [
            {"field": "版本 (Version)", "size": "4bit", "desc": "IP 版本号：4=IPv4，6=IPv6"},
            {"field": "首部长度 (IHL)", "size": "4bit", "desc": "头部长度，单位 4 字节，最小 5（20字节），最大 15（60字节）"},
            {"field": "服务类型 (TOS/DSCP/ECN)", "size": "8bit", "desc": "前 6 位 DSCP 用于 QoS 分类，后 2 位 ECN 用于拥塞通知"},
            {"field": "总长度 (Total Length)", "size": "16bit", "desc": "整个 IP 包的字节数（头部+数据），最大 65535 字节"},
            {"field": "标识 (Identification)", "size": "16bit", "desc": "同一数据包的所有分片共享相同标识，用于重组"},
            {"field": "标志 (Flags)", "size": "3bit", "desc": "DF=1 禁止分片，MF=1 后面还有分片，MF=0 是最后一个分片"},
            {"field": "片偏移 (Fragment Offset)", "size": "13bit", "desc": "本分片在原始数据中的位置，单位 8 字节"},
            {"field": "生存时间 (TTL)", "size": "8bit", "desc": "每经过一个路由器减 1，到 0 时丢弃并返回 ICMP 超时消息"},
            {"field": "协议 (Protocol)", "size": "8bit", "desc": "上层协议类型：1=ICMP，6=TCP，17=UDP，89=OSPF"},
            {"field": "首部校验和 (Header Checksum)", "size": "16bit", "desc": "仅校验 IP 头部（不含数据），每经过一个路由器重新计算"},
            {"field": "源 IP 地址 (Source)", "size": "32bit", "desc": "发送方的 IPv4 地址"},
            {"field": "目的 IP 地址 (Destination)", "size": "32bit", "desc": "接收方的 IPv4 地址"},
        ],
        "example": """**IP 数据包实际抓包分析（Wireshark）：**
```
Internet Protocol Version 4
    0100 .... = Version: 4
    .... 0101 = Header Length: 20 bytes (5)
    Differentiated Services: 0x00 (DSCP: CS0, ECN: Not-ECT)
    Total Length: 60
    Identification: 0x1a2b (6699)
    Flags: 0x4000, Don't fragment
    Fragment Offset: 0
    Time to Live: 64
    Protocol: TCP (6)
    Header Checksum: 0x3c4d [correct]
    Source Address: 192.168.1.100
    Destination Address: 93.184.216.34

# 使用 traceroute 查看数据包经过的路由器
$ traceroute www.example.com
 1  192.168.1.1      1.234 ms   ← 你的路由器
 2  10.0.0.1         5.678 ms   ← ISP 接入设备
 3  203.0.113.1     12.345 ms   ← ISP 骨干路由器
 ...
15  93.184.216.34   45.678 ms   ← 目标服务器

# 每一跳都是一个路由器，TTL 逐级递减
```""",
        "use_cases": [
            "互联网上所有数据传输的基础载体",
            "Web 浏览、邮件、文件传输等都依赖 IP 寻址和路由",
            "企业网络的子网划分和路由规划",
            "CDN 和负载均衡通过 IP 实现流量调度",
            "物联网设备的网络互联",
        ],
        "related": ["IPv4", "IPv6", "ICMP", "ARP", "TCP", "UDP"],
        "algorithms": [
            {
                "name": "最长前缀匹配算法（Longest Prefix Match）",
                "type": "路由查找",
                "desc": "路由器在转发数据包时，需要在路由表中找到与目的 IP 匹配的路由条目。当多条路由都匹配时，选择前缀长度最长的那条（即最精确的匹配）。这是 IP 路由查找的核心算法，通常使用 Trie 树（前缀树）或 TCAM 硬件实现。",
                "steps": [
                    "1. 提取数据包的目的 IP 地址",
                    "2. 在路由表中查找所有匹配的路由条目（目的网络 & 掩码 == 网络地址）",
                    "3. 如果多条匹配，选择子网掩码最长的（前缀最精确）",
                    "4. 将数据包转发到对应的下一跳路由器",
                ],
                "example": """路由表:
目的网络          子网掩码          下一跳
0.0.0.0          0.0.0.0(/0)      10.0.0.1     ← 默认路由
192.168.0.0      255.255.0.0(/16)  10.0.0.2
192.168.1.0      255.255.255.0(/24) 10.0.0.3
192.168.1.128    255.255.255.128(/25) 10.0.0.4

目的IP = 192.168.1.200 的匹配过程:
匹配 /0:   0.0.0.0 & 0.0.0.0 = 0.0.0.0 ✓ (匹配，但最不精确)
匹配 /16:  192.168.1.200 & 255.255.0.0 = 192.168.0.0 ✓
匹配 /24:  192.168.1.200 & 255.255.255.0 = 192.168.1.0 ✓
匹配 /25:  192.168.1.200 & 255.255.255.128 = 192.168.1.128 ✓

选择最长匹配 /25 → 下一跳 10.0.0.4""",
            },
        ],
        "tips": [
            "IP 是不可靠的——不保证送达、不保证顺序、不保证不重复，可靠性由 TCP 保证",
            "IP 是无连接的——每个数据包独立路由，不维护连接状态",
            "TTL 初始值通常为 64（Linux）或 128（Windows），每经过一个路由器减 1",
            "子网掩码决定哪些位是网络号、哪些位是主机号，是 IP 地址规划的核心",
            "私有地址（10.x、172.16-31.x、192.168.x）不能在互联网上路由，需要 NAT 转换",
            "MTU（最大传输单元）通常为 1500 字节，超过此大小的 IP 包会被分片",
            "最长前缀匹配是路由器的核心算法，现代路由器使用 TCAM 硬件加速",
        ],
    },

    "ASCII/UTF-8": {
        "name": "ASCII/UTF-8",
        "summary": "字符编码标准，将字符转换为计算机可处理的数字",
        "what": """ASCII 和 UTF-8 是网络通信中最基础的字符编码标准，负责将人类可读的字符转换为计算机可传输的二进制数据。

**形象理解：**
想象你和朋友约定了一套密码本——字母 A 对应数字 65，B 对应 66，以此类推。ASCII 就是最早的密码本，只覆盖了英文字母、数字和常用符号（共 128 个）。UTF-8 是它的升级版，能覆盖全世界几乎所有语言的字符（超过 14 万个）。

**ASCII（美国信息交换标准代码）：**
- 7 位编码，共 128 个字符（0-127）
- 包含：英文字母（A-Z, a-z）、数字（0-9）、标点符号、控制字符
- 例如：A=65(0x41)，a=97(0x61)，0=48(0x30)
- 控制字符：换行=10(0x0A)，回车=13(0x0D)

**UTF-8（8 位 Unicode 传输格式）：**
- Unicode 的可变长度编码方式
- 英文字符用 1 字节（兼容 ASCII），中文用 3 字节
- 向下兼容 ASCII——纯英文文本的 UTF-8 编码和 ASCII 完全一样
- 是互联网上使用最广泛的字符编码（超过 98% 的网站使用）

**为什么网络协议中到处都是 ASCII/UTF-8：**
HTTP 头部、SMTP 命令、DNS 查询、FTP 命令等都是 ASCII 文本。理解字符编码是理解应用层协议的基础。""",
        "how": """**ASCII 编码原理：**

每个字符对应一个 7 位的数字：
- 'A' = 65 = 01000001
- '0' = 48 = 00110000
- 空格 = 32 = 00100000
- 换行 = 10 = 00001010

**UTF-8 编码规则：**
```
字符范围              编码方式（二进制）                    字节数
U+0000 - U+007F     0xxxxxxx                            1字节（同ASCII）
U+0080 - U+07FF     110xxxxx 10xxxxxx                    2字节
U+0800 - U+FFFF     1110xxxx 10xxxxxx 10xxxxxx           3字节（中文在此范围）
U+10000 - U+10FFFF  11110xxx 10xxxxxx 10xxxxxx 10xxxxxx  4字节（emoji等）
```

**编码示例：**
- 'A' (U+0041) → 01000001 → 1 字节：0x41
- '中' (U+4E2D) → 11100100 10111000 10101101 → 3 字节：0xE4 0xB8 0xAD
- '😀' (U+1F600) → 11110000 10011111 10011000 10000000 → 4 字节

**网络传输中的编码流程：**
1. 程序中的字符串（内存中通常是 UTF-16 或 UTF-32）
2. 编码为 UTF-8 字节序列
3. 通过 TCP/IP 协议栈封装发送
4. 接收方收到字节序列
5. 按照约定的编码方式解码为字符串""",
        "header_fields": [
            {"field": "BOM (Byte Order Mark)", "size": "2-3字节", "desc": "可选的文件头标记，UTF-8 的 BOM 为 0xEF 0xBB 0xBF（不推荐使用）"},
            {"field": "编码字节", "size": "1-4字节/字符", "desc": "UTF-8 每个字符 1-4 字节，ASCII 每字符 1 字节"},
            {"field": "字符集声明", "size": "可变", "desc": "HTTP 头中 Content-Type: text/html; charset=utf-8 声明编码"},
        ],
        "example": """**HTTP 中的字符编码：**
```
# HTTP 响应头声明编码
HTTP/1.1 200 OK
Content-Type: text/html; charset=utf-8
Content-Length: 1234

# HTML 中的编码声明
<meta charset="UTF-8">

# 服务器返回的中文内容
{"message": "你好世界"}  →  UTF-8 编码后传输
```

**SMTP 邮件中的编码：**
```
# 邮件头
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: base64

# 中文邮件内容经 base64 编码后传输
5L2g5aW95LiW55WM  →  "你好世界"
```

**编码错误的典型表现：**
```
# 用 GBK 解码 UTF-8 数据 → 乱码
"你好" (UTF-8: E4B8AD E5A5BD) → "浣犲ソ" (GBK 解码)

# 用 Latin-1 解码 UTF-8 → 更多乱码
"你好" → "ä½ å¥½"
```""",
        "use_cases": [
            "HTTP/HTML 网页内容编码（Web 开发的基础）",
            "SMTP/POP3/IMAP 邮件内容编码",
            "JSON API 数据传输（JSON 默认 UTF-8）",
            "FTP 文件名编码",
            "DNS 域名编码（IDN 国际化域名）",
            "几乎所有应用层协议的文本数据传输",
        ],
        "related": ["HTTP", "SMTP", "FTP", "MIME"],
        "tips": [
            "ASCII 是 UTF-8 的子集——纯英文内容两者完全兼容",
            "中文在 UTF-8 中占 3 字节，在 GBK 中占 2 字节",
            "HTTP/1.1 默认编码是 ISO-8859-1（不是 UTF-8），必须显式声明 charset",
            "JSON 标准（RFC 8259）规定默认使用 UTF-8",
            "BOM（Byte Order Mark）在 UTF-8 中不推荐使用，可能导致兼容问题",
            "编码不匹配是网络应用中常见的 bug 来源，务必在 Content-Type 中明确声明",
        ],
    },

    "JPEG/PNG/GIF": {
        "name": "JPEG/PNG/GIF",
        "summary": "网络中最常用的三种图片格式，各有适用场景",
        "what": """JPEG、PNG 和 GIF 是互联网上使用最广泛的三种图片格式，它们通过不同的压缩算法将图像数据编码为二进制文件，便于网络传输。

**形象理解：**
把图片格式想象成不同的打包方式——JPEG 像真空压缩袋（压缩率高但会损失细节），PNG 像精密保险箱（不损失任何细节但体积大），GIF 像动画翻书（支持动画但颜色有限）。

**JPEG（Joint Photographic Experts Group）：**
- 有损压缩，文件体积小
- 适合照片、复杂色彩的图像
- 不支持透明度、不支持动画
- 压缩率可调（质量越低，文件越小，画质越差）
- 互联网上约 70% 的图片是 JPEG

**PNG（Portable Network Graphics）：**
- 无损压缩，保留所有细节
- 支持透明度（Alpha 通道）——可以做半透明效果
- 不支持动画
- 适合图标、截图、文字图片、需要透明背景的图像
- 文件体积比 JPEG 大

**GIF（Graphics Interchange Format）：**
- 无损压缩，但只支持 256 种颜色
- 支持动画（多帧循环播放）
- 支持 1-bit 透明（完全透明或完全不透明，无半透明）
- 适合简单动画、表情包、小图标
- 文件体积小（因为颜色少）

**在 HTTP 中的传输：**
图片作为二进制数据通过 HTTP 响应传输，Content-Type 头部告诉浏览器这是什么格式的图片。""",
        "how": """**图片在网络中的传输过程：**

1. **浏览器请求图片**：发送 HTTP GET 请求
   ```
   GET /images/photo.jpg HTTP/1.1
   Host: www.example.com
   Accept: image/jpeg, image/png, image/gif, */*
   ```

2. **服务器返回图片**：以二进制数据返回
   ```
   HTTP/1.1 200 OK
   Content-Type: image/jpeg
   Content-Length: 52428
   Cache-Control: max-age=86400

   [二进制图片数据...]
   ```

3. **浏览器渲染**：根据 Content-Type 解码并显示

**JPEG 压缩原理（简化）：**
1. 将 RGB 转换为 YCbCr（亮度+色度）
2. 将图像分成 8×8 的小块
3. 对每个块进行 DCT（离散余弦变换）
4. 量化——丢弃人眼不敏感的高频信息
5. 霍夫曼编码——进一步压缩

**PNG 压缩原理（简化）：**
1. 对每行像素进行预测过滤
2. 使用 DEFLATE 算法（无损）压缩

**GIF 动画原理：**
1. 存储多帧图片
2. 每帧指定显示时间和处置方式
3. 循环播放形成动画""",
        "header_fields": [
            {"field": "JPEG 文件头", "size": "2字节", "desc": "0xFF 0xD8（SOI 标记，图片开始）"},
            {"field": "JPEG 文件尾", "size": "2字节", "desc": "0xFF 0xD9（EOI 标记，图片结束）"},
            {"field": "PNG 文件头", "size": "8字节", "desc": "0x89 0x50 0x4E 0x47 0x0D 0x0A 0x1A 0x0A（.PNG....）"},
            {"field": "GIF 文件头", "size": "6字节", "desc": "GIF87a 或 GIF89a（版本标识）"},
            {"field": "Content-Type", "size": "可变", "desc": "MIME 类型：image/jpeg、image/png、image/gif、image/webp"},
            {"field": "Content-Length", "size": "可变", "desc": "图片文件的字节大小"},
        ],
        "example": """**HTTP 请求和响应中的图片传输：**
```
# 浏览器请求图片
GET /logo.png HTTP/1.1
Host: www.example.com
Accept: image/webp,image/png,image/svg+xml,image/*;q=0.8

# 服务器返回图片
HTTP/1.1 200 OK
Content-Type: image/png
Content-Length: 15360
Cache-Control: public, max-age=31536000
ETag: "abc123"

‰PNG  ← PNG 文件头标识
[二进制数据...]
```

**判断图片格式（通过文件头）：**
```
JPEG: FF D8 FF E0 ...    (以 FF D8 开头)
PNG:  89 50 4E 47 0D...  (以 .PNG 开头)
GIF:  47 49 46 38 39...  (以 GIF89 开头)
WebP: 52 49 46 46 ...    (以 RIFF 开头)
```

**三种格式对比：**
```
特性        JPEG         PNG          GIF
压缩方式    有损         无损         无损
透明度      不支持       支持(Alpha)  支持(1-bit)
动画        不支持       不支持(APNG) 支持
颜色数      1670万       1670万       256
典型用途    照片         图标/截图    动画/表情
文件大小    小           中-大        小
```""",
        "use_cases": [
            "网页中的图片展示（HTML <img> 标签）",
            "CSS 背景图片（background-image: url(...)）",
            "API 返回图片数据（如验证码、二维码）",
            "邮件中的嵌入图片（MIME multipart）",
            "社交媒体图片上传和分享",
            "CDN 图片加速分发",
        ],
        "related": ["HTTP", "MIME", "TCP"],
        "tips": [
            "JPEG 适合照片（色彩丰富），PNG 适合截图和图标（需要清晰边缘）",
            "GIF 动画适合简单动画，复杂动画用视频格式（MP4/WebM）更高效",
            "WebP 是 Google 推出的现代格式，比 JPEG 小 25-34%，同时支持有损和无损",
            "HTTP 的 Accept 头告诉服务器客户端支持哪些图片格式",
            "Base64 编码可以将图片嵌入 HTML/CSS/JSON 中（Data URI），但会增大 33%",
            "图片压缩质量的选择是画质和传输速度的权衡——Web 中通常用 JPEG 质量 80-85%",
        ],
    },
}
