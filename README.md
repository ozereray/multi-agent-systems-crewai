# 🤖 Multi-AI Agent Systems with crewAI

This repository contains a comprehensive collection of autonomous agent projects developed during the **DeepLearning.AI - Multi AI Agent Systems with crewAI** course. It demonstrates the transition from simple single-agent tasks to complex, autonomous, and hierarchical multi-agent orchestrations.

## 🚀 Repository Structure

The projects are organized to show the progression of mastering agentic workflows:

- **`01_Research_and_Write_Article`**: Basic sequential task execution using **Planner**, **Writer**, and **Editor** agents.
- **`02_Customer_Support_Automation`**: Implementation of **Role-Playing**, agent cooperation, and **Memory** management for context retention.
- **`03_Customer_Outreach_Campaign`**: Advanced tool handling, featuring **custom Python tools** (Sentiment Analysis) and directory reading for marketing strategies.
- **`04_Automated_Event_Planning`**: Implementing **Human-in-the-Loop** feedback, parallel (Async) task execution, and **Pydantic** for structured output.
- **`05_Financial_Analysis_System`**: Advanced **Hierarchical Process** orchestration where a **Manager LLM** coordinates specialized analyst and risk agents.
- **`06_Tailor_Job_Applications`**: A full-scale recruitment pipeline using **Semantic Search (`MDXSearchTool`)** and multi-tool research.

## 🛠️ Core Technical Skills Demonstrated

- **Agent Orchestration:** Expertise in Sequential, Parallel (Async), and Hierarchical flows.
- **Tool Engineering:** Building custom tools and integrating standard tools like `SerperDevTool` and `ScrapyTool`.
- **Structured Data:** Using **Pydantic** to ensure reliable and validated JSON outputs.
- **Human-Agent Collaboration:** Integrating human approval steps into autonomous workflows.
- **RAG & Semantic Search:** Querying local documentation using specialized search tools.

## 🏁 Getting Started

### 1. Installation

Clone the repository and install the required dependencies:

```bash
git clone [https://github.com/ozereray/multi-agent-systems-crewai.git](https://github.com/ozereray/multi-agent-systems-crewai.git)
cd multi-agent-systems-crewai
pip install -r requirements.txt
```

### 2. Configuration

Create a .env file in the root directory (use .env.example as a template) and add your API keys:

`text OPENAI_API_KEY=your_openai_api_key SERPER_API_KEY=your_serper_dev_api_key `

### 3. Usage

Run any project by executing its main script:

`bash python 05_Financial_Analysis_System/main.py `
