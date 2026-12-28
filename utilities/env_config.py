import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[1] / ".env", override=False)


def get_env(name):
    value = os.environ.get(name)
    if not value:
        raise RuntimeError(
            "Missing required environment variable: {}. "
            "Set it in the environment or in the repository .env file.".format(name)
        )
    return value
