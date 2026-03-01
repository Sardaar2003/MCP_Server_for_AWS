# 🚀 AI Cloud Controller (MCP + LangChain + AWS)

An AI-powered Cloud Infrastructure Controller that allows users to
manage AWS EC2 instances using natural language.

This project combines:

-   FastAPI (MCP Server)
-   LangChain Tool Binding
-   OpenAI LLM
-   Streamlit Frontend
-   AWS EC2 Integration
-   Dynamic Tool Discovery

------------------------------------------------------------------------

## 🧠 What This Project Does

Instead of manually managing EC2 from AWS Console, you can:

-   🔍 List EC2 instances
-   ▶️ Start EC2 instances
-   ⏹ Stop EC2 instances
-   💬 Interact through natural language chat

Example:

Show my EC2 instances\
Stop instance i-1234567890

The LLM automatically selects the correct tool and executes it via the
MCP server.

------------------------------------------------------------------------

## 🏗 Architecture Overview

Frontend (Streamlit)\
↓\
LangChain LLM Agent\
↓\
Dynamic Tool Binding (via /tools endpoint)\
↓\
MCP Server (FastAPI)\
↓\
AWS EC2 API

------------------------------------------------------------------------

## 📁 Project Structure

MCP_Server_For_AWS/ │ ├── mcp_server/ │ ├── main.py │ ├── registry.py │
└── tools/ │ ├── mcp_client/ │ ├── client.py │ ├── tool_binding.py │ └──
llm_agent.py │ ├── frontend/ │ └── app.py │ └── README.md

------------------------------------------------------------------------

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository

git clone https://github.com/YOUR_USERNAME/ai-cloud-controller.git\
cd ai-cloud-controller

------------------------------------------------------------------------

### 2️⃣ Create virtual environment

python -m venv venv\
venv`\Scripts`{=tex}`\activate   `{=tex}(Windows)

------------------------------------------------------------------------

### 3️⃣ Install dependencies

pip install fastapi uvicorn streamlit langchain langchain-core
langchain-openai boto3 requests

------------------------------------------------------------------------

### 4️⃣ Start MCP Server

cd mcp_server\
uvicorn main:app --reload

Visit:\
http://localhost:8000/tools

------------------------------------------------------------------------

### 5️⃣ Start Frontend

From project root:

python -m streamlit run frontend/app.py

------------------------------------------------------------------------

## 🔐 AWS Credentials

Create an IAM user in AWS:

1.  Go to AWS Console → IAM\
2.  Create new user\
3.  Enable Programmatic Access\
4.  Attach AmazonEC2FullAccess (for testing)\
5.  Copy Access Key + Secret Key

⚠️ Never commit credentials to GitHub.

------------------------------------------------------------------------

## 🔥 Features Implemented

-   Dynamic MCP tool registry\
-   LLM tool-binding via LangChain\
-   EC2 listing tool\
-   EC2 start/stop tool\
-   Validation guardrails\
-   Chat-based frontend

------------------------------------------------------------------------

## 🚀 Future Improvements

-   IAM role-based authentication\
-   Confirmation before destructive actions\
-   Cost monitoring integration\
-   CloudWatch metrics tool\
-   Docker containerization\
-   Deployment to AWS EC2

------------------------------------------------------------------------

## 📌 Author

Built as a GenAI + Cloud Automation project combining LLM orchestration
with real AWS infrastructure control.

------------------------------------------------------------------------

⭐ If you found this useful, consider starring the repository!
