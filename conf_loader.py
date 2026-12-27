import os
import toml

CONFIG_PATH = os.path.join(os.getcwd(), "config.toml")

def get_configurations() -> dict:
    return toml.load(CONFIG_PATH)

def save_configurations(save_data: dict):
    with open(CONFIG_PATH, "w") as file:
        toml.dump(save_data, file)
