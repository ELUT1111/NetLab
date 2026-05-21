# 计算机网络交互学习平台

基于 FastAPI + Jinja2 的计算机网络学习站点，面向计算机网络入门、复习、实验演示和面试备考。项目把协议讲解、分层模型、子网计算、数据流动画、抓包场景、故障排查、拓扑模拟和测验题库整合在一个本地 Web 应用中。

## 功能概览

- 分层模型：OSI 七层模型、TCP/IP 四层模型，以及二者之间的对应关系。
- 学习路线：从基础概念、局域网接入、IP 编址、路由、传输层到 Web、安全和排障。
- 协议详解：覆盖 HTTP/HTTPS、DNS、DHCP、TCP、UDP、IPv4/IPv6、ARP、ICMP、OSPF、BGP、NAT、VLAN、STP、TLS、SFTP、IMAP、POP3、IPSec、IEEE 802.x、10BASE 系列等主题。
- 数据流模拟：支持教材视角的 OSI 封装流程和更贴近真实网络栈的 TCP/IP 流程。
- 子网与路由练习：CIDR、子网掩码、网络地址、广播地址、可用主机范围和最长前缀匹配。
- 实验模块：抓包实验室、PCAP 样例库、协议字段解析器、安全实验、TCP 拥塞控制模拟、路由算法可视化。
- 排障训练：按 DNS、TCP、TLS、HTTP、网关、上游服务等链路定位问题。
- 拓扑模拟：在主机、交换机、路由器、DNS 和 Web 服务器之间模拟同网段交换和跨网段路由。
- 学习辅助：全站搜索、知识测验、考试/面试模式、速查表、概念对比、内容地图和内容健康检查。

## 技术栈

- Python 3.12
- FastAPI
- Uvicorn
- Jinja2
- Pydantic Settings
- Pytest + FastAPI TestClient

## 快速开始

### 1. 创建并激活虚拟环境

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

### 2. 安装依赖

```powershell
pip install -r requirements.txt
```

### 3. 配置环境变量

项目可以直接使用默认配置启动。如需自定义端口、调试模式或数据流动画速度，可复制示例配置：

```powershell
Copy-Item .env.example .env
```

### 4. 启动服务

```powershell
python run.py
```

Windows 下也可以直接运行：

```powershell
.\run.bat
```

默认访问地址：

```text
http://localhost:8000
```

## 配置项

配置通过 `.env` 或环境变量读取，变量名前缀为 `NETLAB_`。

| 变量 | 默认值 | 说明 |
| --- | --- | --- |
| `NETLAB_HOST` | `0.0.0.0` | Uvicorn 监听地址 |
| `NETLAB_PORT` | `8000` | Uvicorn 监听端口 |
| `NETLAB_RELOAD` | `true` | 是否启用自动重载 |
| `NETLAB_DEBUG` | `false` | 是否启用调试模式和更详细日志 |
| `NETLAB_FLOW_STEP_DELAY` | `2.5` | 数据流模拟每一步之间的间隔秒数 |

## 主要页面

| 路径 | 说明 |
| --- | --- |
| `/` | 首页与核心模块入口 |
| `/roadmap` | 计算机网络学习路线 |
| `/learning-graph` | 学习依赖图 |
| `/osi` | OSI 七层模型 |
| `/tcpip` | TCP/IP 四层模型 |
| `/subnetting` | IP 地址与子网划分 |
| `/flow` | 数据流模拟器 |
| `/tcp-congestion` | TCP 拥塞控制模拟器 |
| `/packet-lab` | 抓包实验室 |
| `/pcap-library` | PCAP 样例库 |
| `/field-parser` | 协议字段解析器 |
| `/troubleshooting` | 故障排查训练场 |
| `/topology` | 网络拓扑模拟器 |
| `/routing-visualizer` | 路由算法可视化 |
| `/protocol-map` | 协议关系图 |
| `/protocol/{name}` | 协议详情页 |
| `/security-labs` | 安全专题实验 |
| `/practice-cases` | 综合实战任务 |
| `/network-design` | 网络设计题 |
| `/quiz` | 知识测验 |
| `/exam-mode` | 考试与面试模式 |
| `/search` | 全站搜索 |
| `/compare` | 概念对比 |
| `/cheatsheets` | 可打印速查表 |
| `/content-map` | 内容地图 |
| `/tools` | 常用命令工具 |
| `/health` | 内容健康检查 |
| `/ipv6` | IPv6 专区 |

## API 与 WebSocket

JSON API 统一挂在 `/api` 前缀下，适合给前端交互和测试调用。

| 路径 | 说明 |
| --- | --- |
| `/api/osi-layers` | OSI 分层数据 |
| `/api/tcpip-layers` | TCP/IP 分层数据 |
| `/api/flow-steps` | OSI 视角数据流步骤 |
| `/api/flow-steps/real` | 真实 TCP/IP 视角数据流步骤 |
| `/api/quiz` | 题库数据 |
| `/api/search?q=TCP` | 搜索学习内容 |
| `/api/learning-graph` | 学习依赖图数据 |
| `/api/content-health` | 内容覆盖和健康状态 |
| `/api/advanced-learning` | 高阶学习模块数据 |
| `/api/subnet/calculate?cidr=192.168.10.37/27` | 子网计算 |
| `/api/subnet/practice` | 子网练习题 |
| `/api/route/practice` | 路由匹配练习题 |
| `/api/packet-scenarios` | 抓包实验场景 |
| `/api/troubleshooting-scenarios` | 排障训练场景 |
| `/api/topology` | 拓扑数据 |
| `/api/topology/path?source=pc-a&target=web` | 拓扑路径模拟 |
| `/api/protocol-graph` | 协议关系图数据 |

WebSocket：

```text
ws://localhost:8000/ws/flow
```

发送示例：

```json
{
  "action": "start",
  "message": "Hello, Network!",
  "mode": "osi"
}
```

`mode` 可使用 `osi` 或 `real`。

## 测试

运行全部测试：

```powershell
pytest
```

测试覆盖核心页面渲染、协议详情页解析、API 返回结构、子网计算、拓扑路径模拟和题库基本数据质量。

## 项目结构

```text
network-study/
├── app/
│   ├── data/          # 学习内容、协议资料、题库和实验数据
│   ├── routers/       # 页面路由、JSON API、WebSocket
│   ├── schemas/       # Pydantic 数据结构
│   ├── services/      # 数据加载、子网计算、实验和模拟服务
│   ├── static/        # CSS 与前端 JS
│   └── templates/     # Jinja2 页面模板
├── tests/             # Pytest 测试
├── .env.example       # 环境变量示例
├── requirements.txt   # Python 依赖
├── run.py             # 应用启动入口
└── run.bat            # Windows 启动脚本
```

## 开发备注

- 应用入口是 `app.factory:create_app`，`run.py` 通过 Uvicorn 以 factory 模式启动。
- 静态资源挂载在 `/static`，模板由 `Jinja2Templates` 加载。
- 数据主要存放在 `app/data`，由 `DataService` 统一校验和缓存。
- 本地 `.env`、虚拟环境、测试缓存、日志和 IDE 状态已在 `.gitignore` 中忽略。
