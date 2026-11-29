# TODO: this script can fail from a variety of methods, and we should check for all:
# [ ]: Github cannot be reached
# [ ]: The workflow repo's reference cannot be reached (example: privated)

from _helpers.execute_process import execute_process
from _helpers.get_envs import get_envs


def main():
    envs = get_envs()

    GITHUB_SERVER_URL = envs["GITHUB_SERVER_URL"]
    GITHUB_REPOSITORY = envs["GITHUB_REPOSITORY"]
    SERVER_FOLDER = envs["SERVER_FOLDER"]
    SERVER_NAME = envs["SERVER_NAME"]

    cmd = \
f"""
mkdir {SERVER_FOLDER}
git clone {GITHUB_SERVER_URL}/{GITHUB_REPOSITORY}.git {SERVER_FOLDER}/{SERVER_NAME}
"""

    process = execute_process(cmd)
    

