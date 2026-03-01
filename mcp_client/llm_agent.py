from mcp_client.client import MCPClient
from mcp_client.tool_binding import build_langchain_tools
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage


class MCPAgent:

    def __init__(self, base_url: str):
        self.base_url = base_url
        self.client = MCPClient(base_url)

        self.llm = ChatOpenAI(
            model="gpt-4o-mini",
            temperature=0
        )

        self.tools = build_langchain_tools(base_url)

        # 🔥 Force tool awareness
        self.llm_with_tools = self.llm.bind_tools(
            self.tools,
            tool_choice="auto"   # Important
        )

        self.system_prompt = SystemMessage(
            content="""
You are an AWS Cloud Control Agent.

You have access to tools.

If the user asks about:
- listing EC2 instances
- showing instances
- starting or stopping EC2

You MUST call the appropriate tool.

Do NOT answer from knowledge.
Always use tools when available.
"""
        )

    def run(self, user_input: str, aws_config: dict):       
        lower_input = user_input.lower()
    
        # 🔥 HARD ROUTING FOR LIST
        if "list" in lower_input or "show" in lower_input:
            return self.client.call_tool(
                "list_ec2_instances",
                {},
                aws_config
            )
    
        # 🔥 For start/stop → use LLM
        messages = [
            self.system_prompt,
            HumanMessage(content=user_input)
        ]
    
        response = self.llm_with_tools.invoke(messages)
    
        if response.tool_calls:
    
            tool_call = response.tool_calls[0]
            tool_name = tool_call["name"]
            payload = tool_call.get("args", {})
    
            if tool_name == "ec2_tool" and not payload.get("instance_id"):
                return {
                    "error": "Instance ID required for start/stop."
                }
    
            return self.client.call_tool(
                tool_name,
                payload,
                aws_config
            )
    
        return {
            "error": "Model did not select a tool",
            "model_response": response.content
        }