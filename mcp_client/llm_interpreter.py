from langchain_openai import ChatOpenAI
from langchain.tools import tool
from langchain_core.messages import HumanMessage
import json


llm = ChatOpenAI(
    model="gpt-4o-mini",  # or whichever you're using
    temperature=0
)


def interpret_user_query(user_input: str):

    system_prompt = """
    You are an AWS automation assistant.

    If user wants to start or stop EC2 instance,
    respond ONLY in this JSON format:

    {
        "tool": "ec2_tool",
        "payload": {
            "instance_id": "...",
            "action": "start" or "stop"
        }
    }

    If no tool required, respond:
    {
        "direct_response": "your message"
    }
    """

    response = llm.invoke([
        HumanMessage(content=system_prompt + "\n\nUser: " + user_input)
    ])

    try:
        return json.loads(response.content)
    except:
        return {"direct_response": response.content}