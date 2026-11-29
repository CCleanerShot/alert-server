# TODO: this script can fail from a variety of methods, and we should check for all:
# [ ]: The workflow repo's reference cannot be reached (example: privated)
# [ ]: `GITHUB_REF` cannot be checked out
# [ ]: The location of the config files for the server has changed
# [ ]: `server.yml` is an invalid format
# [ ]: `server.yml` contains invalid values

from _helpers.get_envs import get_envs
from _helpers.send_ssh import send_ssh


def main():
    config = get_envs()

    SERVER_FOLDER = config["SERVER_FOLDER"]
    SERVER_NAME = config["SERVER_NAME"]
    GITHUB_REF = config["GITHUB_REF"]

    cmd = \
f"""
cd "${SERVER_FOLDER}/{SERVER_NAME}"
git pull
git checkout "{GITHUB_REF}"
cp "./config/server.yml" "/etc/ntfy/server.yml"
"""

    process = send_ssh(cmd)