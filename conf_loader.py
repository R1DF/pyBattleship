import os
import toml
from type_aliases import Configurations


CONFIG_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "config.toml")


def get_configurations() -> Configurations:
    return toml.load(CONFIG_PATH)


def save_configurations(save_data: Configurations) -> None:
    with open(CONFIG_PATH, "w") as file:
        toml.dump(save_data, file)
