# TODO: this script can fail from a variety of methods, and we should check for all:
# [ ]: The workflow repo's reference cannot be reached (example: privated)
# [ ]: `GITHUB_REF` cannot be checked out
# [ ]: The location of the config files for the server has changed
# [ ]: `server.yml` is an invalid format
# [ ]: `server.yml` contains invalid values

from _helpers.get_envs import get_envs
from _helpers.execute_process import execute_process
from _helpers.send_ssh import send_ssh


def main():
    envs = get_envs()

    SERVER_FOLDER = envs["SERVER_FOLDER"]
    SERVER_NAME = envs["SERVER_NAME"]
    SSH_KEY_NAME = envs["SSH_KEY_NAME"]
    SSH_USER = envs["SSH_USER"]
    SERVER_HOST = envs["SERVER_HOST"]
    GITHUB_REF = envs["GITHUB_REF"]
    GITHUB_WORKSPACE = envs["GITHUB_WORKSPACE"]

    cmd = \
f"""
scp -i "{GITHUB_WORKSPACE}/{SSH_KEY_NAME}" "{GITHUB_WORKSPACE}/config/server.yml" "{SSH_USER}@{SERVER_HOST}:/etc/ntfy/server.yml"
"""

    execute_process(cmd)

    cmd = \
f"""
cd "${SERVER_FOLDER}/{SERVER_NAME}"
git pull
git checkout "{GITHUB_REF}"
"""
    
    send_ssh(cmd)