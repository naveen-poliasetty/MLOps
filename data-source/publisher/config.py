from pathlib import Path
import yaml

class Config:
    def __init__(self):

        config_path = (
            Path(__file__)
            .resolve()
            .parent.parent
            / "config"
            / "config.yaml"
        )

        with open(config_path, "r") as file:
            self.config = yaml.safe_load(file)

    @property
    def database(self):
        return self.config["database"]

    @property
    def publisher(self):
        return self.config["publisher"]


config = Config()