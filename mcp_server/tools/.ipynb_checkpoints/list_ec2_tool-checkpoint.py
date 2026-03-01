import boto3
from .base import BaseTool


class ListEC2Tool(BaseTool):

    name = "list_ec2_instances"

    description = """
Use this tool to list ALL EC2 instances in the user's AWS account.
This tool should be used when the user asks to:
- show instances
- list instances
- display instances
- see running servers
"""

    input_schema = {
        "type": "object",
        "properties": {},
        "required": []
    }

    def execute(self, payload: dict, aws_config: dict):

        client = boto3.client(
            "ec2",
            region_name=aws_config["region"],
            aws_access_key_id=aws_config["access_key"],
            aws_secret_access_key=aws_config["secret_key"]
        )

        response = client.describe_instances()

        instances = []

        for reservation in response["Reservations"]:
            for instance in reservation["Instances"]:
                instances.append({
                    "instance_id": instance["InstanceId"],
                    "state": instance["State"]["Name"]
                })

        return {
            "status": "success",
            "instances": instances
        }