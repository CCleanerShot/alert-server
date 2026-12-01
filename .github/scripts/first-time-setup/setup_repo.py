# TODO: this script can fail from a variety of methods, and we should check for all:
# [ ]: Github cannot be reached
# [ ]: The workflow repo's reference cannot be reached (example: privated)

from _helpers.get_envs import get_envs
from _helpers.send_ssh import send_ssh


def main():
    envs = get_envs()

    GITHUB_SERVER_URL = envs["GITHUB_SERVER_URL"]
    GITHUB_REPOSITORY = envs["GITHUB_REPOSITORY"]
    SERVER_FOLDER = envs["SERVER_FOLDER"]
    SERVER_NAME = envs["SERVER_NAME"]

    cmd = \
f"""
mkdir -p {SERVER_FOLDER}
git clone {GITHUB_SERVER_URL}/{GITHUB_REPOSITORY}.git {SERVER_FOLDER}/{SERVER_NAME}
"""

    send_ssh(cmd)
    

