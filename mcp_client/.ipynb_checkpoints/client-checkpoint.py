import requests


class MCPClient:

    def __init__(self, base_url):
        self.base_url = base_url

    def call_tool(self, tool, payload, aws_config):
        response = requests.post(
            f"{self.base_url}/execute",
            json={
                "tool": tool,
                "payload": payload,
                "aws_config": aws_config
            }
        )
    
        print("STATUS CODE:", response.status_code)
        print("RAW RESPONSE:", response.text)
    
        return response.json()