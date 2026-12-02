# ?? Autonomous IT Support Agent

An AI-powered Level 1 IT Incident Responder built with Python and the OpenAI SDK (via OpenRouter).

The agent acts as a first responder for server incidents — it investigates, acts, and escalates autonomously using an agentic loop pattern.

---

## ?? How It Works

When a user reports a server issue, the agent runs an **agentic loop**:

```
User reports issue
      ?
AI thinks ? calls a tool (check health / read logs)
      ?
Tool runs ? result sent back to AI
      ?
AI thinks again ? maybe calls another tool
      ?
AI decides: restart? escalate? all clear?
      ?
Final response to user
```

---

## ??? Tools Available to the Agent

| Tool | What it does |
|------|-------------|
| `get_server_health` | Returns CPU % and Memory % for a server |
| `fetch_recent_logs` | Returns the last N log lines for a server |
| `restart_service` | Restarts a service on a given server |
| `escalate_to_engineer` | Creates a ticket and escalates to a human |

---

## ?? Decision Logic

| Condition | Action |
|-----------|--------|
| CPU > 90% | Automatically restart the service |
| Logs show critical dependency failure | Escalate to human engineer |
| Everything normal | Report server as healthy |

---

## ?? Project Structure

```
autonomous-it-support-agent/
+-- README.md           # This file
+-- requirements.txt    # Python dependencies
+-- .gitignore          # Files excluded from git
+-- tools.py            # All 4 tool functions
+-- agent.py            # Agentic loop + tools schema
+-- demo.py             # Run test scenarios
```

---

## ?? Getting Started

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/autonomous-it-support-agent.git
cd autonomous-it-support-agent
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Set your API key
Create a `.env` file in the project root:
```
OPENROUTER_APIKEY=sk-or-v1-your-key-here
```

### 4. Run the demo
```bash
python demo.py
```

---

## ?? Test Scenarios

| Server | Expected Outcome |
|--------|-----------------|
| `payment-server-01` | CPU 98% ? Service restarted |
| `db-node-02` | CPU 12%, clean logs ? All clear |
| `auth-service-03` | Memory 95% ? Restart or escalate |
| `search-index-09` | Dependency failure ? Escalated to engineer |
| `frontend-node-04` | All healthy ? All clear |

---

## ?? Concepts Demonstrated

- **Agentic Loop** — LLM drives the investigation autonomously
- **Tool Calling** — LLM decides which tools to call and when
- **OpenRouter** — OpenAI-compatible API proxy for affordable LLM access
- **Incident Response Logic** — Rule-based decision making integrated with AI reasoning

---

## ?? Tech Stack

- Python 3.10+
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [OpenRouter](https://openrouter.ai) — LLM API
