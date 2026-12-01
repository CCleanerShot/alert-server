import os
from typing import TypedDict

class CurrentEnvironment(TypedDict):
    # Github-Exposed Environment Variables
    GITHUB_REF: str
    GITHUB_REPOSITORY: str
    GITHUB_SERVER_URL: str
    GITHUB_WORKSPACE: str

    # Workflow Secrets
    SERVER_FOLDER: str
    SERVER_HOST: str
    SERVER_NAME: str
    SSH_KEY_NAME: str
    SSH_PRIVATE_KEY: str
    SSH_USER: str

def get_envs() -> CurrentEnvironment:
    envs: CurrentEnvironment = {
        "GITHUB_REF": os.environ["GITHUB_REF"],
        "GITHUB_REPOSITORY": os.environ["GITHUB_REPOSITORY"],
        "GITHUB_SERVER_URL": os.environ["GITHUB_SERVER_URL"],
        "GITHUB_WORKSPACE": os.environ["GITHUB_WORKSPACE"],

        "SERVER_FOLDER": os.environ["SERVER_FOLDER"],
        "SERVER_HOST": os.environ["SERVER_HOST"],
        "SERVER_NAME": os.environ["SERVER_NAME"],
        "SSH_KEY_NAME": os.environ["SSH_KEY_NAME"],
        "SSH_PRIVATE_KEY": os.environ["SSH_PRIVATE_KEY"],
        "SSH_USER": os.environ["SSH_USER"],
    }

    return envs