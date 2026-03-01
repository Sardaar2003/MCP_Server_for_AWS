from fastapi import FastAPI, HTTPException
from registry import TOOL_REGISTRY

app = FastAPI()


@app.get("/tools")
def list_tools():
    return {
        "tools": [
            {
                "name": tool.name,
                "description": tool.description,
                "input_schema": tool.input_schema
            }
            for tool in TOOL_REGISTRY.values()
        ]
    }


@app.post("/execute")
def execute_tool(data: dict):

    try:
        tool_name = data.get("tool")
        payload = data.get("payload", {})
        aws_config = data.get("aws_config")

        if tool_name not in TOOL_REGISTRY:
            return {"error": "Tool not found"}

        if not aws_config:
            return {"error": "AWS config required"}

        result = TOOL_REGISTRY[tool_name].execute(payload, aws_config)

        return result

    except Exception as e:
        return {
            "error": "Server execution failed",
            "details": str(e)
        }