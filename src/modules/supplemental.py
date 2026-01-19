import os

import toml
from munch import munchify

import importlib.resources


def load_config():
    # config_file = importlib.resources.files('test_ai').joinpath('config/config.toml')
    config_file = f'config/config.toml'
    print(f'Loading configuration from {config_file}')
    if not os.path.exists(config_file):
        raise FileNotFoundError(f'Configuration file {config_file} not found.')
    with open(config_file, 'r') as file:
        config = toml.load(file)
    return munchify(config)
