import boto3
from .base import BaseTool


class EC2Tool(BaseTool):

    name = "ec2_tool"

    description = """
Use this tool ONLY when the user explicitly provides an EC2 instance ID
and wants to start or stop that specific instance.
Do NOT use this tool to list instances.
"""

    input_schema = {
        "type": "object",
        "properties": {
            "instance_id": {"type": "string"},
            "action": {"type": "string", "enum": ["start", "stop"]}
        },
        "required": ["instance_id", "action"]
    }

    def execute(self, payload: dict, aws_config: dict):
        if not payload.get("instance_id"):
            return {
                "error": "Instance ID is required for start/stop operations."
                }

        client = boto3.client(
            "ec2",
            region_name=aws_config["region"],
            aws_access_key_id=aws_config["access_key"],
            aws_secret_access_key=aws_config["secret_key"]
        )

        instance_id = payload["instance_id"]
        action = payload["action"]

        if action == "stop":
            response = client.stop_instances(InstanceIds=[instance_id])
        else:
            response = client.start_instances(InstanceIds=[instance_id])

        return {
            "status": "success",
            "instance_id": instance_id,
            "action": action,
            "aws_response": response
        }