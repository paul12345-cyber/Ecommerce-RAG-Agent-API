# E-commerce RAG Agent API

An AI-powered product search agent using Microsoft Foundry, Foundry IQ, Azure AI Search and Azure SQL Database, integrated into a Flask REST API. The agent enables employees to search for products and obtain recommendations using natural language.

## Key Features

- Retrieval-Augmented Generation (RAG) using Foundry IQ
- Structured data ingestion from Azure SQL Database
- Vector search and agentic retrieval
- Microsoft Entra ID authentication
- Flask REST API integration

## RAG Implementation

An Azure SQL Database was created and populated with sample e-commerce product data. Azure AI Search was granted database access through managed identity, and the product data was imported and vectorised to create a search index.

The search index was connected to Foundry IQ as a knowledge source using API key authentication, and a knowledge base was created and integrated into the Foundry agent.

### Azure AI Search Index

The screenshot below demonstrates natural language retrieval from the search index created using Azure SQL Database.

## Architecture

Azure SQL Database → Azure AI Search → Foundry IQ → Microsoft Foundry Agent → Flask REST API

## Setup and Execution

**1. Install dependencies**

```bash
pip install -r requirements.txt
```

**2. Configure environment variables**

Create a `.env` file:

```env
endpoint=your_project_endpoint
agent_name=your_agent_name
```

**3. Authenticate using Microsoft Entra ID**

```bash
az login
```

**4. Run the application**

```bash
python app.py
```

## API Testing

Send a product search request using curl in PowerShell:

```powershell
'{"message":"Recommend a laptop suitable for university students."}' | curl.exe -X POST http://127.0.0.1:5000/api/chat -H "Content-Type: application/json" --data-binary "@-"
```
