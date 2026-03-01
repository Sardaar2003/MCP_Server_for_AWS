from tools.ec2_tool import EC2Tool
from tools.list_ec2_tool import ListEC2Tool

TOOL_REGISTRY = {
    EC2Tool.name: EC2Tool(),
    ListEC2Tool.name: ListEC2Tool()
}