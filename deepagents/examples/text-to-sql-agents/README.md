# Test-to-SQL Deep Agent

A natural language to SQL query agent powered by LangChain's __Deep Agents__ framework. This is an advanced version of a text-to-SQL agent with planning, filesystem, and subagent capabilities.

## What is Deep Agents?

Deep Agents is a sophisticated agent framework built on LangGraph that provides:

- __Planning capabilities__: Break down complex tasks with `write_todos` tool
- __Filesystem backend__: Save and retrieve context with file operations
- __Subagent spawning__: Delegate specialized tasks to focused agents
- __Context management__: Prevent context window overflow on complex tasks

## Demo Database

Uses the [Chinook data](#) - a sample database representing a digital media store.

## Quick Start

### Prerequisites

- Python 3.11 or higher
- Anthropic API key [get one here](#)
- (Optional) LangSmith API key for tracing [sign up here](#)

### Installation

1. Clone the deepagents repository and navigate to this example:

```shell
git clone https://github.com/langchain-ai/deepagents.git
cd deepagents/examples/text-to-sql-agent
```

1. Download the Chinook database:

```shell
# Download the SQLite database file
curl -L -o chinook.db https://github.com/lerocha/chinook-database/raw/master/ChinookDatabase/DataSources/Chinook_Sqlite.sqlite
```

1. Create a virtual environment and install dependencies:

```shell
# Using uv (recommended)
uv venv --python 3.11
source .venv/.bin/activate # On Windows: .venv\Scripts\activate
uv sync
```

1. Set up your environment variables:

```shell
cp .env.example .env
# Edit .env and add your API key
```

Required in `.env`:

```
ANTHROPIC_API_KEY=your_anthropic_api_key_here
```

Optional:

```
LANGCHAIN_TRACING_V2=true
LANGSMITH=ENDPOINT=https://api.smith.langchain.com
LANGCHAIN_API_KEY=your_langsmith_api_key_here
LANGCHAIN_PROJECT=text2sql-deepagent
```

## Usage

### Command Line Interface

Run the agent from the command line with a natural language question:

```shell
python agent.py "What are the top 5 best-selling artists?"
```

```shell
python agent.py "Which employee generated the most revenue by country?"
```

```shell
python agent.py "How many customers are from Canada?"
```

### Programmatic Usage

You can also use the agent in your Python code:

```python
from agent import create_sql_deep_agent

# Create the agent
agent = create_sql_deep_agent()

# Ask a question
results = agent.invoke({
    "messages": [{"role": "user", "content": "What are the top 5 best-selling artists?"}]
})
```

print(result["messages"][-1].content)


## How the Deep Agents Works

### Architecture

```
User Question
|
Deep Agent (with planning)
    |- write_todos (plan the approach)
    |- SQL Tools
    |   |- list_table
    |   |- get_schema
    |   |- query_checker
    |   |- execute_query
    |- Filesystem Tools (optional)
    |   |- ls
    |   |- read_file
    |   |- write_file
    |   |- edit_file
    |- Subagent Spawning (optional)

SQLite Database (Chinook)
|
Formatted Answer
```

### Configuration

Deep Agents uses __progressive disclosure__ with memory files and skills:

__AGENTS.md__ (always loaded) - Contains:

- Agents identity and role
- Core principles and safety rules
- General guidelines
- Communication style

__skills/__ (loaded on-demand) - Specialized workflows:

- __query-writing__ - How to write and execute SQL queries (simple and complex)
- __schema-exploration__ - How to discover database structure and relationships

The agent sees skill descriptions in its context but only loads the full SKILL.md instructions when it determines which skill is needed for the current task. This __progressive disclosure__ pattern keeps context efficient while providing deep expertise when needed.

## Example Queries

### Simple Query

```
"How many customers are from Canada?"
```

The agent will directly query and return the count.

### Complex Query with Planning

```
"Which employee generated the most revenue and from which countries?"
```

The agent will:

1. Use `write_code` to plan the approach
1. Identify required tables (Employee, Invoice, Customer)
1. Plan the JOIN structure
1. Execute the query
1. Format results with analysis

## Deep Agent Output Example

The Deep Agent shows its reasoning process:

```
Question: Which employee generated the most revenue by country?

[Planning Step]
Using write_todos:
- [ ] List tables in database
- [ ] Examine Employee and Invoice schemas
- [ ] Plan multi-table JOIN query
- [ ] Execute and aggregate by employee and country
- [ ] Format results

[Execution Steps]
1. Listing tables...
1. Getting schema for: Employee, InvoiceLine, Customer
1. Generating SQL query...
1. Executing query...
1. Formatting results...

[Final Answer]
Employee Jane Peacock (ID: 3) generated the most revenue...
Top countries: USA ($1000), Canada ($500)...
```

## Project Structure

```
text-to-sql-agent/
|- agent.py             # Core Deep Agent implementation with CLI
|- AGENTS.md            # Agent identity and general instructions (always loaded)
|- skills/              # Specialized workflows (loaded on-demand)
|   |- query-writing/
|   |   |- SKILL.md     # SQL query writing workflow
|   |- schema-exploration/
|       |- SKILL.md     # Database structure discovery workflow
|- chinook.db           # Sample SQLite database (downloaded, gitignored)
|- pyproject.toml       # Project configuration and dependencies
|- uv.lock              # Locked dependency versions
|- .env.example         # Environment variable template
|- .gitignore           # Git ignore rules
|- text-to-sql-langsmith-trace.png  # LangSmith trace example image
|- README.md            # This file
```

## Resources

- Deep Agents Documentation
- LangChain
- Claude Sonnet 4.5
- Chinook Database
- LangChain Academy
- Code of Conduct

