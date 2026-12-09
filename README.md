# Google ADK Agents

A collection of example agents built with the [Google Agent Development Kit (ADK)](https://google.github.io/adk-docs/).
Each directory is a separate ADK agent.

## Agents

| Directory | Description |
| --- | --- |
| `code_execution_agent` | Answers questions and runs Python for calculations or data analysis. |
| `combined_agent_tool` | Combines web search with a current-time tool for IANA time zones. |
| `refund_agent` | Demo assistant for checking CampusX refund eligibility and submitting simulated refund requests. |
| `shivam_bot` | General-purpose assistant using Gemini. |
| `structured_output_agent` | Extracts student enquiry details into a validated Pydantic schema. |
| `ticket_classifier_agent` | Classifies support messages by category, urgency, and need for human review. |
| `web_search_agent` | Answers questions using Tavily web search. |
| `world_clock_agent` | Returns the current time and date for a requested location. |

## Setup

Use Python 3.10 or newer and install the dependencies:

```bash
python -m pip install google-adk litellm langchain-tavily
```

Configure the credentials required by the agent you want to run. Set them in your shell or in an `.env` file in that agent's directory:

- Gemini agents: `GOOGLE_API_KEY`
- Groq-hosted models used through LiteLLM: `GROQ_API_KEY`
- Agents that use Tavily search: `TAVILY_API_KEY`

Never commit API keys or other credentials. Agent-local `.env` files are ignored by Git.

## Run an agent

From the repository root, start an agent with the ADK CLI:

```bash
adk run world_clock_agent
```

Replace `world_clock_agent` with any agent directory from the table above. To use the ADK web interface instead, run:

```bash
adk web
```

## Refund demo data

`refund_agent` uses the SQLite database `refund_agent/campusx.db` with sample students, courses, and enrollments. It does not transfer money. To create a fresh sample database, run:

```bash
python refund_agent/setup_database.py
```

The setup script exits without overwriting an existing database; remove or back up the existing database yourself before recreating it.
