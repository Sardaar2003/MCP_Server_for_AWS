# AI Cloud Controller

An AI-powered Cloud Infrastructure Controller that enables users to
manage AWS EC2 instances using natural language.

This project integrates:

-   FastAPI (MCP Server)
-   LangChain Tool Binding
-   OpenAI LLM
-   Streamlit Frontend
-   AWS EC2 Integration
-   Dynamic Tool Discovery Architecture

------------------------------------------------------------------------

## Overview

AI Cloud Controller allows users to interact with AWS infrastructure
using conversational commands instead of manually navigating the AWS
Console.

### Example Commands

    Show my EC2 instances
    Stop instance i-1234567890abcdef0
    Start instance i-0987654321abcdef0

The system dynamically selects the appropriate tool and executes actions
through a structured MCP (Model Control Plane) server.

------------------------------------------------------------------------

## Architecture

    Streamlit Frontend
            │
            ▼
    LangChain LLM Agent
            │
            ▼
    Dynamic Tool Binding (via /tools endpoint)
            │
            ▼
    FastAPI MCP Server
            │
            ▼
    AWS EC2 API

### Key Design Principles

-   Dynamic tool discovery
-   Clear separation between reasoning layer and execution layer
-   Multi-user AWS credential handling (runtime injection)
-   Validation guardrails before destructive operations
-   Modular and extensible tool registry

------------------------------------------------------------------------

## Project Structure

    MCP_Server_For_AWS/
    │
    ├── mcp_server/
    │   ├── main.py
    │   ├── registry.py
    │   └── tools/
    │
    ├── mcp_client/
    │   ├── client.py
    │   ├── tool_binding.py
    │   └── llm_agent.py
    │
    ├── frontend/
    │   └── app.py
    │
    └── README.md

------------------------------------------------------------------------

## Installation

### 1. Clone the Repository

    git clone https://github.com/YOUR_USERNAME/ai-cloud-controller.git
    cd ai-cloud-controller

### 2. Create Virtual Environment

Windows:

    python -m venv venv
    venv\Scripts\activate

### 3. Install Dependencies

    pip install fastapi uvicorn streamlit langchain langchain-core langchain-openai boto3 requests

------------------------------------------------------------------------

## Running the Application

### Start MCP Server

    cd mcp_server
    uvicorn main:app --reload

Verify tool discovery:

    http://localhost:8000/tools

### Start Frontend

From project root:

    python -m streamlit run frontend/app.py

------------------------------------------------------------------------

## AWS Setup

1.  Go to AWS Console → IAM
2.  Create a new user
3.  Enable Programmatic Access
4.  Attach `AmazonEC2FullAccess` (for testing)
5.  Copy Access Key ID and Secret Access Key

Credentials are provided at runtime via the UI and are not stored.

------------------------------------------------------------------------

## Implemented Features

-   Dynamic MCP tool registry
-   LLM tool-binding via LangChain
-   EC2 instance listing
-   EC2 start/stop operations
-   Input validation guardrails
-   Chat-based user interface

------------------------------------------------------------------------

## Security Considerations

-   Credentials are never hardcoded
-   Runtime validation prevents malformed API calls
-   Tool execution is separated from LLM reasoning layer

------------------------------------------------------------------------

## Future Enhancements

-   IAM role-based authentication
-   Confirmation workflow before destructive actions
-   Cost monitoring integration
-   CloudWatch metrics tool
-   Docker containerization
-   Production deployment on AWS EC2

------------------------------------------------------------------------

## Author

Built as an advanced GenAI + Cloud Automation project demonstrating LLM
orchestration integrated with real AWS infrastructure control.

------------------------------------------------------------------------

If you find this project useful, consider starring the repository.
