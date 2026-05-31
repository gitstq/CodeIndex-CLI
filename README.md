<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8+-blue.svg" alt="Python 3.8+">
  <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="MIT License">
  <img src="https://img.shields.io/badge/Dependencies-0-red.svg" alt="Zero Dependencies">
  <img src="https://img.shields.io/badge/Languages-45+-orange.svg" alt="45+ Languages">
  <img src="https://img.shields.io/badge/MCP-Native-purple.svg" alt="MCP Native">
</p>

<h1 align="center">🔍 CodeIndex-CLI</h1>

<p align="center">
  <strong>轻量级终端 AI 代码仓库语义索引与上下文优化引擎</strong><br>
  <em>Lightweight Terminal AI Code Repository Semantic Indexing & Context Optimization Engine</em>
</p>

<p align="center">
  <a href="#简体中文">简体中文</a> | <a href="#繁體中文">繁體中文</a> | <a href="#english">English</a>
</p>

---

<a id="简体中文"></a>

# 🇨🇳 简体中文

## 🎉 项目介绍

### 🎯 定位

**CodeIndex-CLI** 是一款专为开发者打造的**轻量级终端 AI 代码仓库语义索引与上下文优化引擎**。它能够在不依赖任何外部库的前提下，对代码仓库进行深度语义分析，构建高效的倒排索引，并提供精准的混合搜索能力。

### 💪 核心价值

- **零依赖安装**：纯 Python 标准库实现，`pip install` 即用，无需折腾复杂环境
- **智能语义搜索**：TF-IDF + BM25 双引擎混合排序，搜索结果精准且可调优
- **AI 上下文优化**：为 LLM/AI 编程助手提供高质量、低噪声的代码上下文，大幅提升 AI 编码效率
- **全语言覆盖**：原生支持 45+ 编程语言的语法感知解析

### 🔥 解决的痛点

| 痛点 | CodeIndex-CLI 的方案 |
|------|----------------------|
| AI 编码助手上下文窗口有限 | 智能提取关键代码片段，压缩上下文体积 |
| 大型仓库搜索效率低下 | 倒排索引 + BM25 排序，毫秒级响应 |
| 依赖安装繁琐，环境冲突多 | 零外部依赖，Python 3.8+ 即可运行 |
| 跨语言项目统一分析困难 | 45+ 语言统一解析，函数/类/导入自动提取 |
| 缺少与 AI 工具链的集成 | MCP 原生支持，即插即用 |

### 🌟 自研差异化亮点

1. **纯标准库实现**：不依赖 `numpy`、`scikit-learn` 等重型库，TF-IDF 和 BM25 算法全部手写，极致轻量
2. **可配置混合权重**：TF-IDF 与 BM25 的权重比例可自由调节，适配不同搜索场景
3. **语法感知提取**：不仅搜索文本，更能理解函数签名、类定义、导入关系等代码结构
4. **TUI 交互式仪表盘**：终端内实时查看索引状态、搜索结果、仓库统计，体验丝滑
5. **MCP 原生集成**：作为 MCP Server 运行，无缝对接 Claude Desktop、Cursor 等 AI 工具

### 💡 灵感来源

灵感来源于日常使用 AI 编码助手时，上下文窗口总是不够用的困境。我们希望构建一个轻量、快速、智能的代码索引工具，让 AI 能够精准地获取所需代码上下文，从而显著提升 AI 辅助编程的效率和质量。

---

## ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 🚫 **零外部依赖** | 纯 Python 标准库实现，无需安装任何第三方包 |
| 🔍 **TF-IDF + BM25 混合搜索** | 双引擎协同，搜索结果精准可调，权重自由配置 |
| 🌐 **45+ 编程语言支持** | Python、JavaScript、TypeScript、Go、Rust、Java、C/C++、Ruby、PHP 等 |
| 🧠 **智能代码提取** | 自动识别并提取函数定义、类声明、导入语句等关键结构 |
| 📊 **TUI 交互式仪表盘** | 终端内可视化展示索引状态、搜索结果、仓库统计信息 |
| 🔌 **MCP 原生支持** | 作为 MCP Server 运行，无缝集成 Claude Desktop、Cursor 等 AI 工具 |
| 📤 **多格式导出** | 支持 JSON、Markdown、CSV 三种格式导出索引数据 |
| ⚡ **毫秒级搜索** | 倒排索引架构，大型仓库也能快速响应 |
| 🎛️ **灵活配置** | 支持配置文件自定义索引参数、搜索权重、排除规则等 |
| 🧹 **一键清理** | 快速清除索引缓存，保持工作目录整洁 |

---

## 🚀 快速开始

### 📋 环境要求

- **Python** 3.8 或更高版本
- **操作系统**：Linux / macOS / Windows
- **网络**：无需网络连接（离线可用）

### 📦 安装方式

**方式一：pip 安装（推荐）**

```bash
pip install codeindex-cli
```

**方式二：从源码安装**

```bash
git clone https://github.com/your-username/CodeIndex-CLI.git
cd CodeIndex-CLI
pip install .
```

### 🏃 快速运行

```bash
# 1️⃣ 进入你的代码仓库
cd /path/to/your/project

# 2️⃣ 构建索引
codeindex index .

# 3️⃣ 搜索代码
codeindex search "函数名或关键词"

# 4️⃣ 启动 TUI 仪表盘
codeindex tui

# 5️⃣ 查看仓库统计
codeindex stats
```

---

## 📖 详细使用指南

### 🔧 全部子命令一览

#### 1. `codeindex index` — 构建索引

对指定目录构建语义索引，提取函数、类、导入等代码结构。

```bash
# 对当前目录构建索引
codeindex index .

# 对指定目录构建索引
codeindex index /path/to/project

# 递归索引，指定最大深度
codeindex index . --depth 10

# 排除特定目录
codeindex index . --exclude "node_modules,vendor,.git,dist,build"
```

#### 2. `codeindex search` — 语义搜索

使用 TF-IDF + BM25 混合算法搜索代码。

```bash
# 基本搜索
codeindex search "parse_config"

# 指定搜索结果数量
codeindex search "database connection" --top 20

# 调整搜索权重（TF-IDF 权重 0.4，BM25 权重 0.6）
codeindex search "auth middleware" --tfidf-weight 0.4 --bm25-weight 0.6

# 按文件类型过滤
codeindex search "class User" --ext py

# 显示详细评分信息
codeindex search "handle_request" --verbose
```

#### 3. `codeindex stats` — 仓库统计

查看代码仓库的详细统计信息。

```bash
# 查看整体统计
codeindex stats

# 按语言分类统计
codeindex stats --by-language

# 输出为 JSON 格式
codeindex stats --format json
```

#### 4. `codeindex export` — 导出数据

将索引数据导出为多种格式。

```bash
# 导出为 JSON
codeindex export --format json --output index_data.json

# 导出为 Markdown
codeindex export --format markdown --output index_report.md

# 导出为 CSV
codeindex export --format csv --output index_data.csv
```

#### 5. `codeindex tui` — 交互式仪表盘

启动终端 TUI 仪表盘，实时查看索引状态和搜索结果。

```bash
# 启动 TUI
codeindex tui

# 指定刷新间隔（秒）
codeindex tui --refresh 2
```

#### 6. `codeindex mcp` — MCP 服务器模式

以 MCP Server 模式运行，供 AI 工具调用。

```bash
# 在默认端口启动 MCP 服务器
codeindex mcp

# 指定端口
codeindex mcp --port 8765

# 指定监听地址
codeindex mcp --host 127.0.0.1 --port 8765
```

#### 7. `codeindex clean` — 清理索引

清除索引缓存数据。

```bash
# 清除当前项目的索引
codeindex clean

# 清除指定项目的索引
codeindex clean /path/to/project

# 强制清除所有缓存
codeindex clean --all
```

#### 8. `codeindex languages` — 支持的语言列表

查看所有支持的编程语言。

```bash
# 列出所有支持的语言
codeindex languages

# 查看支持的语言总数
codeindex languages --count
```

### ⚙️ 配置文件

在项目根目录创建 `.codeindexrc` 配置文件：

```yaml
# .codeindexrc
index:
  depth: 10
  exclude:
    - node_modules
    - vendor
    - .git
    - dist
    - build
    - __pycache__
    - .venv

search:
  tfidf_weight: 0.5
  bm25_weight: 0.5
  default_top: 10

mcp:
  host: "127.0.0.1"
  port: 8765

export:
  default_format: json
```

### 📝 使用示例

**场景一：为 AI 编码助手提供上下文**

```bash
# 索引仓库
codeindex index .

# 搜索相关代码并导出为 JSON 供 AI 使用
codeindex search "user authentication" --top 5 --verbose > context.json
```

**场景二：大型项目代码导航**

```bash
# 构建索引
codeindex index /path/to/large-project --depth 15

# 启动 TUI 仪表盘进行交互式浏览
codeindex tui
```

**场景三：与 Claude Desktop 集成**

```bash
# 启动 MCP 服务器
codeindex mcp --port 8765

# 在 Claude Desktop 的 MCP 配置中添加：
# {
#   "mcpServers": {
#     "codeindex": {
#       "command": "codeindex",
#       "args": ["mcp", "--port", "8765"]
#     }
#   }
# }
```

---

## 💡 设计思路与迭代规划

### 🏗️ 设计理念

1. **极简主义**：零外部依赖，一个文件即可运行，降低使用门槛
2. **算法优先**：自研 TF-IDF 和 BM25 实现，确保搜索质量的同时保持轻量
3. **工具链友好**：MCP 原生支持，与 AI 编码工具无缝集成
4. **渐进式复杂度**：简单场景一行命令搞定，复杂场景提供丰富配置选项

### 🔧 技术选型

| 选型 | 理由 |
|------|------|
| Python 标准库 | 零依赖，跨平台兼容性最佳 |
| TF-IDF | 经典且有效的词频-逆文档频率算法，适合代码搜索 |
| BM25 | 信息检索领域的黄金标准，对长文本和短查询均有良好表现 |
| 倒排索引 | 搜索引擎经典数据结构，支持毫秒级查询 |
| MCP 协议 | AI 工具链的事实标准，原生集成无需适配层 |

### 🗺️ 迭代规划

- [x] **v0.1** — 核心索引引擎 + 基础搜索
- [x] **v0.2** — TF-IDF + BM25 混合搜索
- [x] **v0.3** — TUI 交互式仪表盘
- [x] **v0.4** — MCP 服务器模式
- [ ] **v0.5** — 语义嵌入搜索（本地向量索引）
- [ ] **v0.6** — Git 历史感知索引（增量更新）
- [ ] **v0.7** — 代码关系图谱（调用链分析）
- [ ] **v0.8** — 插件系统（自定义语言解析器）
- [ ] **v1.0** — 稳定版发布

---

## 📦 安装与部署指南

### 📥 pip 安装（推荐）

```bash
# 从 PyPI 安装
pip install codeindex-cli

# 升级到最新版
pip install --upgrade codeindex-cli
```

### 🔨 从源码安装

```bash
# 克隆仓库
git clone https://github.com/your-username/CodeIndex-CLI.git
cd CodeIndex-CLI

# 安装
pip install .

# 开发模式安装（可编辑）
pip install -e .
```

### 📋 系统要求

| 项目 | 最低要求 | 推荐配置 |
|------|---------|---------|
| Python | 3.8+ | 3.10+ |
| 内存 | 64MB | 256MB+ |
| 磁盘空间 | 10MB | 100MB+（取决于仓库大小） |
| 操作系统 | Linux / macOS / Windows | 任意 |

### 🐳 Docker 部署（可选）

```bash
# 构建镜像
docker build -t codeindex-cli .

# 运行容器
docker run -it -v /path/to/project:/workspace codeindex-cli index /workspace
docker run -it -v /path/to/project:/workspace codeindex-cli search "关键词"
```

---

## 🤝 贡献指南

我们欢迎并感谢每一位贡献者！以下是贡献流程：

### 📌 贡献流程

1. **Fork** 本仓库
2. 创建特性分支：`git checkout -b feature/your-feature-name`
3. 提交更改：`git commit -m "feat: 添加某功能"`
4. 推送分支：`git push origin feature/your-feature-name`
5. 提交 **Pull Request**

### 📝 Commit 规范

请遵循 [Conventional Commits](https://www.conventionalcommits.org/) 规范：

```
feat: 新功能
fix: 修复 Bug
docs: 文档更新
style: 代码格式（不影响功能）
refactor: 重构
perf: 性能优化
test: 测试相关
chore: 构建/工具链相关
```

### 🐛 Issue 规范

提交 Issue 时，请包含以下信息：

- **问题描述**：清晰描述遇到的问题
- **复现步骤**：详细的操作步骤
- **环境信息**：操作系统、Python 版本、CodeIndex-CLI 版本
- **期望行为**：你期望的正确行为
- **实际行为**：实际观察到的错误行为
- **日志/截图**：相关的错误日志或截图

---

## 📄 开源协议

本项目基于 [MIT License](https://opensource.org/licenses/MIT) 开源。

```
MIT License

Copyright (c) 2024 CodeIndex-CLI Contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

<p align="center">
  Made with ❤️ by CodeIndex-CLI Contributors
</p>

---

<a id="繁體中文"></a>

# 🇹🇼 繁體中文

## 🎉 專案介紹

### 🎯 定位

**CodeIndex-CLI** 是一款專為開發者打造的**輕量級終端 AI 程式碼倉庫語義索引與上下文最佳化引擎**。它能夠在不依賴任何外部函式庫的前提下，對程式碼倉庫進行深度語義分析，建構高效的倒排索引，並提供精準的混合搜尋能力。

### 💪 核心價值

- **零依賴安裝**：純 Python 標準函式庫實作，`pip install` 即用，無需折腾複雜環境
- **智慧語義搜尋**：TF-IDF + BM25 雙引擎混合排序，搜尋結果精準且可調優
- **AI 上下文最佳化**：為 LLM/AI 程式設計助手提供高品質、低雜訊的程式碼上下文，大幅提升 AI 編碼效率
- **全語言覆蓋**：原生支援 45+ 程式設計語言的語法感知解析

### 🔥 解決的痛點

| 痛點 | CodeIndex-CLI 的方案 |
|------|----------------------|
| AI 編碼助手上下文視窗有限 | 智慧提取關鍵程式碼片段，壓縮上下文體積 |
| 大型倉庫搜尋效率低落 | 倒排索引 + BM25 排序，毫秒級回應 |
| 依賴安裝繁瑣，環境衝突多 | 零外部依賴，Python 3.8+ 即可運行 |
| 跨語言專案統一分析困難 | 45+ 語言統一解析，函式/類別/匯入自動提取 |
| 缺少與 AI 工具鏈的整合 | MCP 原生支援，即插即用 |

### 🌟 自研差異化亮點

1. **純標準函式庫實作**：不依賴 `numpy`、`scikit-learn` 等重型函式庫，TF-IDF 和 BM25 演算法全部手寫，極致輕量
2. **可配置混合權重**：TF-IDF 與 BM25 的權重比例可自由調節，適配不同搜尋場景
3. **語法感知提取**：不僅搜尋文字，更能理解函式簽名、類別定義、匯入關係等程式碼結構
4. **TUI 互動式儀表板**：終端內即時查看索引狀態、搜尋結果、倉庫統計，體驗絲滑
5. **MCP 原生整合**：作為 MCP Server 運行，無縫對接 Claude Desktop、Cursor 等 AI 工具

### 💡 靈感來源

靈感來源於日常使用 AI 編碼助手時，上下文視窗總是不夠用的困境。我們希望建構一個輕量、快速、智慧的程式碼索引工具，讓 AI 能夠精準地取得所需程式碼上下文，從而顯著提升 AI 輔助程式設計的效率與品質。

---

## ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 🚫 **零外部依賴** | 純 Python 標準函式庫實作，無需安裝任何第三方套件 |
| 🔍 **TF-IDF + BM25 混合搜尋** | 雙引擎協同，搜尋結果精準可調，權重自由配置 |
| 🌐 **45+ 程式設計語言支援** | Python、JavaScript、TypeScript、Go、Rust、Java、C/C++、Ruby、PHP 等 |
| 🧠 **智慧程式碼提取** | 自動識別並提取函式定義、類別宣告、匯入語句等關鍵結構 |
| 📊 **TUI 互動式儀表板** | 終端內視覺化展示索引狀態、搜尋結果、倉庫統計資訊 |
| 🔌 **MCP 原生支援** | 作為 MCP Server 運行，無縫整合 Claude Desktop、Cursor 等 AI 工具 |
| 📤 **多格式匯出** | 支援 JSON、Markdown、CSV 三種格式匯出索引資料 |
| ⚡ **毫秒級搜尋** | 倒排索引架構，大型倉庫也能快速回應 |
| 🎛️ **靈活配置** | 支援設定檔自訂索引參數、搜尋權重、排除規則等 |
| 🧹 **一鍵清理** | 快速清除索引快取，保持工作目錄整潔 |

---

## 🚀 快速開始

### 📋 環境需求

- **Python** 3.8 或更高版本
- **作業系統**：Linux / macOS / Windows
- **網路**：無需網路連線（離線可用）

### 📦 安裝方式

**方式一：pip 安裝（推薦）**

```bash
pip install codeindex-cli
```

**方式二：從原始碼安裝**

```bash
git clone https://github.com/your-username/CodeIndex-CLI.git
cd CodeIndex-CLI
pip install .
```

### 🏃 快速運行

```bash
# 1️⃣ 進入你的程式碼倉庫
cd /path/to/your/project

# 2️⃣ 建構索引
codeindex index .

# 3️⃣ 搜尋程式碼
codeindex search "函式名稱或關鍵詞"

# 4️⃣ 啟動 TUI 儀表板
codeindex tui

# 5️⃣ 查看倉庫統計
codeindex stats
```

---

## 📖 詳細使用指南

### 🔧 全部子指令一覽

#### 1. `codeindex index` — 建構索引

對指定目錄建構語義索引，提取函式、類別、匯入等程式碼結構。

```bash
# 對當前目錄建構索引
codeindex index .

# 對指定目錄建構索引
codeindex index /path/to/project

# 遞迴索引，指定最大深度
codeindex index . --depth 10

# 排除特定目錄
codeindex index . --exclude "node_modules,vendor,.git,dist,build"
```

#### 2. `codeindex search` — 語義搜尋

使用 TF-IDF + BM25 混合演算法搜尋程式碼。

```bash
# 基本搜尋
codeindex search "parse_config"

# 指定搜尋結果數量
codeindex search "database connection" --top 20

# 調整搜尋權重（TF-IDF 權重 0.4，BM25 權重 0.6）
codeindex search "auth middleware" --tfidf-weight 0.4 --bm25-weight 0.6

# 按檔案類型過濾
codeindex search "class User" --ext py

# 顯示詳細評分資訊
codeindex search "handle_request" --verbose
```

#### 3. `codeindex stats` — 倉庫統計

查看程式碼倉庫的詳細統計資訊。

```bash
# 查看整體統計
codeindex stats

# 按語言分類統計
codeindex stats --by-language

# 輸出為 JSON 格式
codeindex stats --format json
```

#### 4. `codeindex export` — 匯出資料

將索引資料匯出為多種格式。

```bash
# 匯出為 JSON
codeindex export --format json --output index_data.json

# 匯出為 Markdown
codeindex export --format markdown --output index_report.md

# 匯出為 CSV
codeindex export --format csv --output index_data.csv
```

#### 5. `codeindex tui` — 互動式儀表板

啟動終端 TUI 儀表板，即時查看索引狀態和搜尋結果。

```bash
# 啟動 TUI
codeindex tui

# 指定重新整理間隔（秒）
codeindex tui --refresh 2
```

#### 6. `codeindex mcp` — MCP 伺服器模式

以 MCP Server 模式運行，供 AI 工具呼叫。

```bash
# 在預設連接埠啟動 MCP 伺服器
codeindex mcp

# 指定連接埠
codeindex mcp --port 8765

# 指定監聽位址
codeindex mcp --host 127.0.0.1 --port 8765
```

#### 7. `codeindex clean` — 清理索引

清除索引快取資料。

```bash
# 清除當前專案的索引
codeindex clean

# 清除指定專案的索引
codeindex clean /path/to/project

# 強制清除所有快取
codeindex clean --all
```

#### 8. `codeindex languages` — 支援的語言列表

查看所有支援的程式設計語言。

```bash
# 列出所有支援的語言
codeindex languages

# 查看支援的語言總數
codeindex languages --count
```

### ⚙️ 設定檔

在專案根目錄建立 `.codeindexrc` 設定檔：

```yaml
# .codeindexrc
index:
  depth: 10
  exclude:
    - node_modules
    - vendor
    - .git
    - dist
    - build
    - __pycache__
    - .venv

search:
  tfidf_weight: 0.5
  bm25_weight: 0.5
  default_top: 10

mcp:
  host: "127.0.0.1"
  port: 8765

export:
  default_format: json
```

### 📝 使用範例

**場景一：為 AI 編碼助手提供上下文**

```bash
# 索引倉庫
codeindex index .

# 搜尋相關程式碼並匯出為 JSON 供 AI 使用
codeindex search "user authentication" --top 5 --verbose > context.json
```

**場景二：大型專案程式碼導航**

```bash
# 建構索引
codeindex index /path/to/large-project --depth 15

# 啟動 TUI 儀表板進行互動式瀏覽
codeindex tui
```

**場景三：與 Claude Desktop 整合**

```bash
# 啟動 MCP 伺服器
codeindex mcp --port 8765

# 在 Claude Desktop 的 MCP 設定中新增：
# {
#   "mcpServers": {
#     "codeindex": {
#       "command": "codeindex",
#       "args": ["mcp", "--port", "8765"]
#     }
#   }
# }
```

---

## 💡 設計思路與迭代規劃

### 🏗️ 設計理念

1. **極簡主義**：零外部依賴，一個檔案即可運行，降低使用門檻
2. **演算法優先**：自研 TF-IDF 和 BM25 實作，確保搜尋品質的同時保持輕量
3. **工具鏈友善**：MCP 原生支援，與 AI 編碼工具無縫整合
4. **漸進式複雜度**：簡單場景一行指令搞定，複雜場景提供豐富設定選項

### 🔧 技術選型

| 選型 | 理由 |
|------|------|
| Python 標準函式庫 | 零依賴，跨平台相容性最佳 |
| TF-IDF | 經典且有效的詞頻-逆文件頻率演算法，適合程式碼搜尋 |
| BM25 | 資訊檢索領域的黃金標準，對長文字和短查詢均有良好表現 |
| 倒排索引 | 搜尋引擎經典資料結構，支援毫秒級查詢 |
| MCP 協定 | AI 工具鏈的事實標準，原生整合無需適配層 |

### 🗺️ 迭代規劃

- [x] **v0.1** — 核心索引引擎 + 基礎搜尋
- [x] **v0.2** — TF-IDF + BM25 混合搜尋
- [x] **v0.3** — TUI 互動式儀表板
- [x] **v0.4** — MCP 伺服器模式
- [ ] **v0.5** — 語義嵌入搜尋（本地向量索引）
- [ ] **v0.6** — Git 歷史感知索引（增量更新）
- [ ] **v0.7** — 程式碼關係圖譜（呼叫鏈分析）
- [ ] **v0.8** — 插件系統（自訂語言解析器）
- [ ] **v1.0** — 穩定版發布

---

## 📦 安裝與部署指南

### 📥 pip 安裝（推薦）

```bash
# 從 PyPI 安裝
pip install codeindex-cli

# 升級到最新版
pip install --upgrade codeindex-cli
```

### 🔨 從原始碼安裝

```bash
# 複製倉庫
git clone https://github.com/your-username/CodeIndex-CLI.git
cd CodeIndex-CLI

# 安裝
pip install .

# 開發模式安裝（可編輯）
pip install -e .
```

### 📋 系統需求

| 項目 | 最低需求 | 推薦配置 |
|------|---------|---------|
| Python | 3.8+ | 3.10+ |
| 記憶體 | 64MB | 256MB+ |
| 磁碟空間 | 10MB | 100MB+（取決於倉庫大小） |
| 作業系統 | Linux / macOS / Windows | 任意 |

### 🐳 Docker 部署（可選）

```bash
# 建構映像
docker build -t codeindex-cli .

# 運行容器
docker run -it -v /path/to/project:/workspace codeindex-cli index /workspace
docker run -it -v /path/to/project:/workspace codeindex-cli search "關鍵詞"
```

---

## 🤝 貢獻指南

我們歡迎並感謝每一位貢獻者！以下是貢獻流程：

### 📌 貢獻流程

1. **Fork** 本倉庫
2. 建立特性分支：`git checkout -b feature/your-feature-name`
3. 提交變更：`git commit -m "feat: 新增某功能"`
4. 推送分支：`git push origin feature/your-feature-name`
5. 提交 **Pull Request**

### 📝 Commit 規範

請遵循 [Conventional Commits](https://www.conventionalcommits.org/) 規範：

```
feat: 新功能
fix: 修復 Bug
docs: 文件更新
style: 程式碼格式（不影響功能）
refactor: 重構
perf: 效能最佳化
test: 測試相關
chore: 建構/工具鏈相關
```

### 🐛 Issue 規範

提交 Issue 時，請包含以下資訊：

- **問題描述**：清晰描述遇到的問題
- **重現步驟**：詳細的操作步驟
- **環境資訊**：作業系統、Python 版本、CodeIndex-CLI 版本
- **期望行為**：你期望的正確行為
- **實際行為**：實際觀察到的錯誤行為
- **日誌/截圖**：相關的錯誤日誌或截圖

---

## 📄 開源協議

本專案基於 [MIT License](https://opensource.org/licenses/MIT) 開源。

```
MIT License

Copyright (c) 2024 CodeIndex-CLI Contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

<p align="center">
  Made with ❤️ by CodeIndex-CLI Contributors
</p>

---

<a id="english"></a>

# 🇬🇧 English

## 🎉 Project Introduction

### 🎯 Positioning

**CodeIndex-CLI** is a **lightweight terminal AI code repository semantic indexing and context optimization engine** built specifically for developers. It performs deep semantic analysis on code repositories, builds efficient inverted indexes, and provides precise hybrid search capabilities -- all without any external dependencies.

### 💪 Core Value

- **Zero-Dependency Installation**: Pure Python standard library implementation, ready to use with `pip install`, no complex environment setup needed
- **Intelligent Semantic Search**: TF-IDF + BM25 dual-engine hybrid ranking, precise and tunable search results
- **AI Context Optimization**: Provides high-quality, low-noise code context for LLM/AI coding assistants, significantly boosting AI coding efficiency
- **Full Language Coverage**: Natively supports syntax-aware parsing for 45+ programming languages

### 🔥 Pain Points Solved

| Pain Point | CodeIndex-CLI Solution |
|------------|------------------------|
| Limited context windows for AI coding assistants | Intelligently extracts key code snippets, compressing context size |
| Slow search in large repositories | Inverted index + BM25 ranking, millisecond-level response |
| Cumbersome dependency installation, environment conflicts | Zero external dependencies, runs on Python 3.8+ |
| Difficult unified analysis across language projects | 45+ languages unified parsing, automatic function/class/import extraction |
| Lack of integration with AI toolchains | MCP native support, plug-and-play |

### 🌟 Self-Developed Differentiation Highlights

1. **Pure Standard Library Implementation**: No dependency on `numpy`, `scikit-learn`, or other heavy libraries. TF-IDF and BM25 algorithms are fully hand-written for extreme lightweight performance
2. **Configurable Hybrid Weights**: TF-IDF and BM25 weight ratios are freely adjustable to adapt to different search scenarios
3. **Syntax-Aware Extraction**: Goes beyond text search to understand function signatures, class definitions, import relationships, and other code structures
4. **TUI Interactive Dashboard**: Real-time viewing of index status, search results, and repository statistics within the terminal
5. **MCP Native Integration**: Runs as an MCP Server, seamlessly connecting with Claude Desktop, Cursor, and other AI tools

### 💡 Inspiration

Inspired by the everyday struggle of running out of context windows when using AI coding assistants. We wanted to build a lightweight, fast, and intelligent code indexing tool that enables AI to precisely retrieve the code context it needs, thereby significantly improving the efficiency and quality of AI-assisted programming.

---

## ✨ Core Features

| Feature | Description |
|---------|-------------|
| 🚫 **Zero External Dependencies** | Pure Python standard library implementation, no third-party packages needed |
| 🔍 **TF-IDF + BM25 Hybrid Search** | Dual-engine collaboration, precise and tunable search results with configurable weights |
| 🌐 **45+ Programming Languages** | Python, JavaScript, TypeScript, Go, Rust, Java, C/C++, Ruby, PHP, and more |
| 🧠 **Intelligent Code Extraction** | Automatically identifies and extracts function definitions, class declarations, import statements, and other key structures |
| 📊 **TUI Interactive Dashboard** | Visual display of index status, search results, and repository statistics in the terminal |
| 🔌 **MCP Native Support** | Runs as an MCP Server, seamlessly integrating with Claude Desktop, Cursor, and other AI tools |
| 📤 **Multi-Format Export** | Supports JSON, Markdown, and CSV export formats for index data |
| ⚡ **Millisecond-Level Search** | Inverted index architecture, fast response even for large repositories |
| 🎛️ **Flexible Configuration** | Supports configuration files for customizing index parameters, search weights, exclusion rules, and more |
| 🧹 **One-Click Cleanup** | Quickly clears index cache to keep your working directory clean |

---

## 🚀 Quick Start

### 📋 Requirements

- **Python** 3.8 or higher
- **Operating System**: Linux / macOS / Windows
- **Network**: No network connection required (works offline)

### 📦 Installation

**Option 1: pip install (Recommended)**

```bash
pip install codeindex-cli
```

**Option 2: Install from source**

```bash
git clone https://github.com/your-username/CodeIndex-CLI.git
cd CodeIndex-CLI
pip install .
```

### 🏃 Quick Run

```bash
# 1️⃣ Navigate to your code repository
cd /path/to/your/project

# 2️⃣ Build the index
codeindex index .

# 3️⃣ Search code
codeindex search "function_name_or_keyword"

# 4️⃣ Launch TUI dashboard
codeindex tui

# 5️⃣ View repository statistics
codeindex stats
```

---

## 📖 Detailed Usage Guide

### 🔧 Complete Subcommand Reference

#### 1. `codeindex index` — Build Index

Build a semantic index for the specified directory, extracting functions, classes, imports, and other code structures.

```bash
# Build index for the current directory
codeindex index .

# Build index for a specific directory
codeindex index /path/to/project

# Recursive indexing with maximum depth
codeindex index . --depth 10

# Exclude specific directories
codeindex index . --exclude "node_modules,vendor,.git,dist,build"
```

#### 2. `codeindex search` — Semantic Search

Search code using the TF-IDF + BM25 hybrid algorithm.

```bash
# Basic search
codeindex search "parse_config"

# Specify number of results
codeindex search "database connection" --top 20

# Adjust search weights (TF-IDF weight 0.4, BM25 weight 0.6)
codeindex search "auth middleware" --tfidf-weight 0.4 --bm25-weight 0.6

# Filter by file extension
codeindex search "class User" --ext py

# Show detailed scoring information
codeindex search "handle_request" --verbose
```

#### 3. `codeindex stats` — Repository Statistics

View detailed statistics of your code repository.

```bash
# View overall statistics
codeindex stats

# Statistics grouped by language
codeindex stats --by-language

# Output in JSON format
codeindex stats --format json
```

#### 4. `codeindex export` — Export Data

Export index data in multiple formats.

```bash
# Export as JSON
codeindex export --format json --output index_data.json

# Export as Markdown
codeindex export --format markdown --output index_report.md

# Export as CSV
codeindex export --format csv --output index_data.csv
```

#### 5. `codeindex tui` — Interactive Dashboard

Launch the terminal TUI dashboard for real-time index status and search results.

```bash
# Launch TUI
codeindex tui

# Specify refresh interval (seconds)
codeindex tui --refresh 2
```

#### 6. `codeindex mcp` — MCP Server Mode

Run as an MCP Server for AI tool integration.

```bash
# Start MCP server on default port
codeindex mcp

# Specify port
codeindex mcp --port 8765

# Specify listening address
codeindex mcp --host 127.0.0.1 --port 8765
```

#### 7. `codeindex clean` — Clean Index

Clear index cache data.

```bash
# Clean index for the current project
codeindex clean

# Clean index for a specific project
codeindex clean /path/to/project

# Force clean all caches
codeindex clean --all
```

#### 8. `codeindex languages` — Supported Languages

View all supported programming languages.

```bash
# List all supported languages
codeindex languages

# View total number of supported languages
codeindex languages --count
```

### ⚙️ Configuration File

Create a `.codeindexrc` configuration file in your project root:

```yaml
# .codeindexrc
index:
  depth: 10
  exclude:
    - node_modules
    - vendor
    - .git
    - dist
    - build
    - __pycache__
    - .venv

search:
  tfidf_weight: 0.5
  bm25_weight: 0.5
  default_top: 10

mcp:
  host: "127.0.0.1"
  port: 8765

export:
  default_format: json
```

### 📝 Usage Examples

**Scenario 1: Providing Context for AI Coding Assistants**

```bash
# Index the repository
codeindex index .

# Search relevant code and export as JSON for AI consumption
codeindex search "user authentication" --top 5 --verbose > context.json
```

**Scenario 2: Large Project Code Navigation**

```bash
# Build the index
codeindex index /path/to/large-project --depth 15

# Launch TUI dashboard for interactive browsing
codeindex tui
```

**Scenario 3: Integration with Claude Desktop**

```bash
# Start MCP server
codeindex mcp --port 8765

# Add to Claude Desktop MCP configuration:
# {
#   "mcpServers": {
#     "codeindex": {
#       "command": "codeindex",
#       "args": ["mcp", "--port", "8765"]
#     }
#   }
# }
```

---

## 💡 Design Philosophy & Roadmap

### 🏗️ Design Principles

1. **Minimalism**: Zero external dependencies, runs from a single file, lowering the barrier to entry
2. **Algorithm First**: Custom TF-IDF and BM25 implementations ensuring search quality while remaining lightweight
3. **Toolchain Friendly**: MCP native support for seamless integration with AI coding tools
4. **Progressive Complexity**: One command for simple scenarios, rich configuration options for complex ones

### 🔧 Technical Choices

| Choice | Rationale |
|--------|-----------|
| Python Standard Library | Zero dependencies, best cross-platform compatibility |
| TF-IDF | Classic and effective term frequency-inverse document frequency algorithm, well-suited for code search |
| BM25 | The gold standard in information retrieval, performs well for both long texts and short queries |
| Inverted Index | Classic search engine data structure, supports millisecond-level queries |
| MCP Protocol | The de facto standard for AI toolchains, native integration without adaptation layers |

### 🗺️ Roadmap

- [x] **v0.1** — Core indexing engine + basic search
- [x] **v0.2** — TF-IDF + BM25 hybrid search
- [x] **v0.3** — TUI interactive dashboard
- [x] **v0.4** — MCP server mode
- [ ] **v0.5** — Semantic embedding search (local vector index)
- [ ] **v0.6** — Git history-aware indexing (incremental updates)
- [ ] **v0.7** — Code relationship graph (call chain analysis)
- [ ] **v0.8** — Plugin system (custom language parsers)
- [ ] **v1.0** — Stable release

---

## 📦 Installation & Deployment Guide

### 📥 pip Install (Recommended)

```bash
# Install from PyPI
pip install codeindex-cli

# Upgrade to the latest version
pip install --upgrade codeindex-cli
```

### 🔨 Install from Source

```bash
# Clone the repository
git clone https://github.com/your-username/CodeIndex-CLI.git
cd CodeIndex-CLI

# Install
pip install .

# Development mode install (editable)
pip install -e .
```

### 📋 System Requirements

| Item | Minimum | Recommended |
|------|---------|-------------|
| Python | 3.8+ | 3.10+ |
| Memory | 64MB | 256MB+ |
| Disk Space | 10MB | 100MB+ (depends on repository size) |
| Operating System | Linux / macOS / Windows | Any |

### 🐳 Docker Deployment (Optional)

```bash
# Build the image
docker build -t codeindex-cli .

# Run the container
docker run -it -v /path/to/project:/workspace codeindex-cli index /workspace
docker run -it -v /path/to/project:/workspace codeindex-cli search "keyword"
```

---

## 🤝 Contributing Guide

We welcome and appreciate every contributor! Here is the contribution workflow:

### 📌 Contribution Workflow

1. **Fork** this repository
2. Create a feature branch: `git checkout -b feature/your-feature-name`
3. Commit your changes: `git commit -m "feat: add some feature"`
4. Push the branch: `git push origin feature/your-feature-name`
5. Submit a **Pull Request**

### 📝 Commit Convention

Please follow the [Conventional Commits](https://www.conventionalcommits.org/) specification:

```
feat: New feature
fix: Bug fix
docs: Documentation update
style: Code formatting (no functional change)
refactor: Code refactoring
perf: Performance optimization
test: Test-related
chore: Build/toolchain related
```

### 🐛 Issue Guidelines

When submitting an issue, please include the following information:

- **Problem Description**: Clear description of the issue encountered
- **Steps to Reproduce**: Detailed steps to reproduce the problem
- **Environment Info**: Operating system, Python version, CodeIndex-CLI version
- **Expected Behavior**: What you expect the correct behavior to be
- **Actual Behavior**: The actual erroneous behavior observed
- **Logs/Screenshots**: Relevant error logs or screenshots

---

## 📄 License

This project is open-sourced under the [MIT License](https://opensource.org/licenses/MIT).

```
MIT License

Copyright (c) 2024 CodeIndex-CLI Contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

<p align="center">
  Made with ❤️ by CodeIndex-CLI Contributors
</p>
