# EzuraArc Agent Lab

## Day 1 - First LLM Call

A simple Gemini-powered terminal chatbot using Python.

## Setup

1. Create and activate a virtual environment.
2. Install dependencies:

   pip install -r requirements.txt

3. Add your Gemini API key to `.env`:

   GEMINI_API_KEY=your_api_key

## Run

python day1/hello_llm.py


## Day 3 – Tool Calling by Hand

### Agent Loop Architecture

The agent uses Gemini function calling and executes tools through Python functions. No agent framework is used.

```mermaid
flowchart TD
    A([User sends a message]) --> B[Python sends message and tool declarations to Gemini]
    B --> C{Does Gemini request a tool?}
    C -- Yes --> D[Python receives tool name and arguments]
    D --> E[Python executes the requested function]
    E --> F[Python logs tool name, arguments, result and execution time]
    F --> G[Python sends the tool result back to Gemini]
    G --> H{Maximum 5 steps reached?}
    H -- No --> B
    H -- Yes --> I([Stop the loop])
    C -- No --> J([Display Gemini final response])
```

### Self-Check Questions

**1. Who actually runs the tool: the model or your code?**

My Python code runs the tool. Gemini only decides which tool to call and provides the arguments. Python executes the corresponding function and sends the result back to Gemini.

**2. Why does the loop need a step limit?**

A step limit prevents the agent from repeatedly calling tools without reaching a final answer. It protects against infinite loops, unnecessary API requests and excessive costs.

**3. What makes a tool description good or bad?**

A good tool description clearly explains:
- What the tool does.
- When the model should use it.
- What arguments it requires.
- What type of result it returns.

A bad description is vague, incomplete or confusing. It can cause the model to select the wrong tool or provide incorrect arguments.

### Day 3 Deliverables

- `day3/agent.py` – Manual Gemini agent loop.
- `day3/tools.py` – Python tool implementations.
- `data/services.json` – Fictional sample service catalogue.
- `day3/logs/agent.log` – Tool execution logs.
- `day3/logs/sample_conversations.md` – Five documented examples, including a failed tool-handler test.