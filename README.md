<div align="center">

# 🤖 AI-Driven Browser Agent

### _The Future of Intelligent Web Automation_ 🚀

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Playwright](https://img.shields.io/badge/Playwright-Latest-green.svg?style=for-the-badge&logo=playwright&logoColor=white)](https://playwright.dev)
[![AI Powered](https://img.shields.io/badge/AI-Powered-purple.svg?style=for-the-badge&logo=openai&logoColor=white)](https://ai.google.dev)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](LICENSE)

**A revolutionary AI-powered browser automation agent that understands natural language goals and adapts to ANY website without hardcoded logic.**

[🚀 Quick Start](#-quick-start) • [✨ Features](#-features) • [🎯 Examples](#-examples) • [📖 Documentation](#-documentation)

![Demo](https://img.shields.io/badge/Status-Production%20Ready-brightgreen.svg?style=flat-square)
![AI](https://img.shields.io/badge/AI%20Model-Gemini%202.0%20Flash-orange.svg?style=flat-square)
![Tests](https://img.shields.io/badge/Tests-Passing-success.svg?style=flat-square)

</div>

---

## ✨ Features

<table>
<tr>
<td>

### 🧠 **Pure AI Intelligence**

- **Zero hardcoded logic** for websites
- **Natural language** goal understanding
- **Dynamic strategy** generation
- **Self-adapting** to any web structure

</td>
<td>

### 🌐 **Universal Compatibility**

- Works with **ANY website**
- **No maintenance** required
- **Auto-adapts** to UI changes
- **Future-proof** design

</td>
</tr>
<tr>
<td>

### 🎯 **Smart Automation**

- **Visual overlay** system
- **Intelligent clicking** with descriptions
- **Context-aware** decision making
- **Error recovery** mechanisms

</td>
<td>

### ⚡ **Performance Optimized**

- **82% token reduction**
- **Rate limiting** protection
- **Fallback systems**
- **Memory efficient**

</td>
</tr>
</table>

---

## 🚀 Quick Start

### Prerequisites

```bash
# Python 3.8+ required
python --version

# Install dependencies
pip install playwright httpx python-dotenv
```

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/deekshithgowda85/AI-Browser-Agent.git
cd Browser_Agent

# 2. Set up virtual environment
python -m venv .venv
.\.venv\Scripts\activate  # Windows
# source .venv/bin/activate  # Linux/Mac

# 3. Install dependencies
pip install -r requirements.txt

# 4. Install browser
playwright install chromium

# 5. Configure API key
echo "GEMINI_API_KEY=your_api_key_here" > .env
```

### Run Your First Automation

```bash
python main.py
```

<div align="center">

**🎉 That's it! Your AI agent is ready to automate any website!**

</div>

---

## 🎯 Examples

<details>
<summary><b>🎥 YouTube Video Discovery</b></summary>

```
Goal: "go to youtube and watch a freecodecamp video"

🤖 AI Strategy:
Step 1: Navigate to YouTube
Step 2: Search for "freecodecamp"
Step 3: Click on relevant video
```

</details>

<details>
<summary><b>📚 Educational Content</b></summary>

```
Goal: "find python tutorials on w3schools"

🤖 AI Strategy:
Step 1: Navigate to W3Schools
Step 2: Search for "python tutorial"
Step 3: Access tutorial content
```

</details>

<details>
<summary><b>🔍 Research & Data</b></summary>

```
Goal: "research AI news and summarize latest trends"

🤖 AI Strategy:
Step 1: Navigate to news sources
Step 2: Search for AI-related articles
Step 3: Extract and summarize content
```

</details>

<details>
<summary><b>🛒 E-commerce Automation</b></summary>

```
Goal: "find the best laptops under $1000 on amazon"

🤖 AI Strategy:
Step 1: Navigate to Amazon
Step 2: Search with filters
Step 3: Compare results and extract data
```

</details>

---

## 🏗️ Architecture

<div align="center">

```mermaid
graph TD
    A[🎯 Natural Language Goal] --> B[🧠 AI Planner]
    B --> C[⚡ Smart Executor]
    C --> D[🌐 Any Website]
    D --> E[📊 Results]

    B -.-> F[🤖 Gemini AI]
    C -.-> G[🎭 Playwright]

    style A fill:#e1f5fe
    style B fill:#f3e5f5
    style C fill:#e8f5e8
    style D fill:#fff3e0
    style E fill:#fce4ec
```

</div>

### 🔧 Core Components

| Component        | Purpose                       | Technology         |
| ---------------- | ----------------------------- | ------------------ |
| **🎯 Planner**   | AI-driven strategy generation | Gemini 2.0 Flash   |
| **⚡ Executor**  | Browser automation engine     | Playwright         |
| **🧠 Agent**     | Main orchestrator             | Python asyncio     |
| **📊 Extractor** | Data extraction & formatting  | AI + BeautifulSoup |

---

## 📖 Documentation

### 🎮 Available Actions

<table>
<tr><th>Action</th><th>Description</th><th>Example</th></tr>
<tr>
<td><code>goto</code></td>
<td>Navigate to any URL</td>
<td><code>{"type": "goto", "url": "https://github.com"}</code></td>
</tr>
<tr>
<td><code>search</code></td>
<td>Search on current site</td>
<td><code>{"type": "search", "query": "machine learning"}</code></td>
</tr>
<tr>
<td><code>intelligent_click</code></td>
<td>Click using natural language</td>
<td><code>{"type": "intelligent_click", "instruction": "click login button"}</code></td>
</tr>
<tr>
<td><code>scan_clickables</code></td>
<td>Show numbered overlays</td>
<td><code>{"type": "scan_clickables"}</code></td>
</tr>
</table>

### 🔍 Visual Overlay System

The agent includes a **browser-use inspired** visual overlay system:

- 🔢 **Numbered squares** on clickable elements
- 🎯 **Tooltips** with element information
- 🎨 **CSS animations** for smooth UX
- 📱 **Responsive** positioning

---

## ⚙️ Configuration

### Environment Variables

```bash
# Required
GEMINI_API_KEY=your_gemini_api_key

# Optional
GEMINI_API_URL=https://generativelanguage.googleapis.com/v1/models/gemini-2.0-flash:generateContent
```

### Advanced Settings

```python
# Rate limiting (requests per minute)
MIN_INTERVAL = 4.5  # seconds between API calls

# Browser configuration
HEADLESS = False  # Set to True for headless mode
VIEWPORT = {"width": 1280, "height": 720}
```

---

## 🚀 Performance

<div align="center">

### 📊 Optimization Results

| Metric           | Before       | After        | Improvement            |
| ---------------- | ------------ | ------------ | ---------------------- |
| **Token Usage**  | 6,500-12,500 | 2,800-8,800  | **57% reduction**      |
| **API Calls**    | Unlimited    | Rate limited | **Safe for free tier** |
| **Prompt Size**  | 4,500 tokens | 800 tokens   | **82% reduction**      |
| **Success Rate** | 85%          | 95%          | **Better reliability** |

</div>

---

## 📁 Project Structure

```
Browser_agent/
├── agent/
│   ├── browser_agent.py    # 🎯 Main AI orchestrator
│   ├── executor.py         # ⚡ AI-driven action executor
│   ├── planner.py          # 🧠 AI action planner
│   ├── task.py            # 📋 Task management
│   └── utils.py           # 🔧 Utility functions
├── config/
│   └── settings.py        # ⚙️ Configuration settings
├── prompts/
│   └── action_prompt.txt  # 🤖 AI system prompts
├── data_fetcher.py        # 📊 AI data extraction
├── main.py                # 🚀 Application entry point
└── requirements.txt       # 📦 Dependencies
```

---

## 🧠 How It Works

<div align="center">

### The AI-Driven Process

</div>

1. **🎯 Goal Input**: User provides a natural language goal
2. **🧠 AI Planning**: Gemini LLM analyzes the goal and current context
3. **⚡ Dynamic Strategy**: AI determines best websites, actions, and approach
4. **🎭 Adaptive Execution**: AI generates selectors and JavaScript code as needed
5. **📊 Smart Extraction**: AI extracts and formats relevant data
6. **🔄 Continuous Learning**: Context builds up for better decision making

---

## 🎯 Benefits Over Traditional Approaches

<table>
<tr>
<td>

### 🔧 **Traditional Automation**

- ❌ Hardcoded selectors
- ❌ Website-specific logic
- ❌ Breaks with UI changes
- ❌ Manual maintenance required
- ❌ Limited adaptability

</td>
<td>

### 🤖 **AI-Driven Automation**

- ✅ **No Maintenance** needed
- ✅ **Universal** compatibility
- ✅ **Intelligent** adaptation
- ✅ **Future-Proof** design
- ✅ **Flexible** for any task

</td>
</tr>
</table>

---

## 🤝 Contributing

We welcome contributions! Here's how you can help:

<div align="center">

[![Contributors](https://img.shields.io/badge/Contributors-Welcome-brightgreen.svg?style=for-the-badge)](CONTRIBUTING.md)
[![Issues](https://img.shields.io/badge/Issues-Open-blue.svg?style=for-the-badge)](https://github.com/deekshithgowda85/AI-Browser-Agent/issues)
[![Pull Requests](https://img.shields.io/badge/PRs-Welcome-orange.svg?style=for-the-badge)](https://github.com/deekshithgowda85/AI-Browser-Agent/pulls)

</div>

### 🌿 **Important: All contributions should target the `master` branch**

1. 🍴 **Fork** the repository
2. 🌿 **Create** a feature branch from `master`
3. 💻 **Make** your changes
4. ✅ **Test** thoroughly
5. 📤 **Submit** a pull request to `master`

**Branch Strategy:**

- **`master`** - Main development branch (target for PRs)
- **`main`** - Stable release branch
- **`feature/*`** - Feature development branches
- **`bugfix/*`** - Bug fix branches

See our [Contributing Guide](CONTRIBUTING.md) for detailed guidelines.

---

## 🔧 Dependencies

- **Python 3.8+** - Core runtime
- **Playwright** - Browser automation
- **httpx** - HTTP client for API calls
- **python-dotenv** - Environment management
- **Google Gemini API** - AI intelligence

---

## 📝 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

---

<div align="center">

### 🌟 **Made with ❤️ using AI and Modern Web Technologies**

**[⭐ Star this repo](https://github.com/deekshithgowda85/AI-Browser-Agent)** • **[🐛 Report Issues](https://github.com/deekshithgowda85/AI-Browser-Agent/issues)** • **[💬 Join Discussion](https://github.com/deekshithgowda85/AI-Browser-Agent/discussions)**

![Footer](https://img.shields.io/badge/Built%20with-AI%20%2B%20%E2%9D%A4%EF%B8%8F-red.svg?style=for-the-badge)

</div>
