class BaseTool:
    name: str = ""
    description: str = ""
    input_schema: dict = {}

    def execute(self, payload: dict, aws_config: dict):
        raise NotImplementedError