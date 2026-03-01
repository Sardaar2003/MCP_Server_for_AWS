import requests
from langchain_core.tools import StructuredTool
from pydantic import create_model


def fetch_tools(base_url: str):
    response = requests.get(f"{base_url}/tools")
    return response.json()["tools"]


def build_langchain_tools(base_url: str):

    tools_metadata = fetch_tools(base_url)
    langchain_tools = []

    for tool_meta in tools_metadata:

        tool_name = tool_meta["name"]
        description = tool_meta["description"]

        input_schema = tool_meta.get("input_schema", {})
        properties = input_schema.get("properties", {})

        if not properties:
            continue  # skip malformed tool

        # Build dynamic Pydantic model
        fields = {
            key: (str, ...)
            for key in properties.keys()
        }

        DynamicModel = create_model(
            f"{tool_name}_Schema",
            **fields
        )

        # Tool executor returns structured call
        def make_executor(name):
            def tool_executor(**kwargs):
                return {
                    "tool": name,
                    "payload": kwargs
                }
            return tool_executor

        langchain_tool = StructuredTool.from_function(
            func=make_executor(tool_name),
            name=tool_name,
            description=description,
            args_schema=DynamicModel
        )

        langchain_tools.append(langchain_tool)

    return langchain_tools