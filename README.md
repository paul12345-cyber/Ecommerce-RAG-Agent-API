# E-commerce RAG Agent API

An AI-powered product search agent using Microsoft Foundry, Foundry IQ, Azure AI Search and Azure SQL Database, integrated into a Flask REST API. The agent enables employees to search for products and obtain recommendations using natural language.

## Key Features

- Retrieval-Augmented Generation (RAG) using Foundry IQ
- Structured data ingestion from Azure SQL Database
- Vector search and agentic retrieval
- Microsoft Entra ID authentication
- Prompt engineering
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

## Automated Testing

Automated testing is implemented using `pytest`, the Flask test client and Python's `unittest.mock` library to validate API functionality, input validation and exception handling.

The test suite covers:

- Valid product search requests.
- Missing user messages.
- Empty user messages.
- Invalid message types.
- Malformed JSON payloads.
- Azure Foundry service failures.

Azure Foundry service calls are mocked to enable automated testing without consuming Azure resources or requiring cloud authentication.

### Example Test

```python
def test_missing_message(client):
    response = client.post("/api/chat", json={})
    assert response.status_code == 400
```

### Run Automated Tests

```bash
python -m pytest testing/testing_app.py -v
```

**Test Results:** All six automated tests passed successfully (6/6).

## RAG Evaluation

The RAG pipeline was manually assessed using principles of the **RAG Triad** framework:

- **Context Relevance:** Retrieved product information was inspected using Azure AI Search Explorer to assess its relevance to user queries.
- **Groundedness:** Agent responses were compared against retrieved product information and Azure SQL Database records to identify unsupported or fabricated information.
- **Answer Relevance:** Generated responses were assessed through the Foundry playground and Flask REST API to determine whether they addressed user queries.
