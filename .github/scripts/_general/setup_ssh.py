# TODO: this script can fail from a variety of methods, and we should check for all:
# [ ]: `SSH_PRIVATE_KEY` is invalid
# [ ]: `SERVER_HOST` cannot be reached
# [ ]: `SERVER_HOST` does not have corresponding SSH public key
# [ ]: `ssh-keyscan` is not available

from _helpers.execute_process import execute_process
from _helpers.get_envs import get_envs


def main():
    envs = get_envs()

    GITHUB_WORKSPACE = envs["GITHUB_WORKSPACE"]
    SERVER_HOST = envs["SERVER_HOST"]
    SSH_KEY_NAME = envs["SSH_KEY_NAME"]
    SSH_PRIVATE_KEY = envs["SSH_PRIVATE_KEY"]

    cmd = \
f"""
echo "{SSH_PRIVATE_KEY}" > "{GITHUB_WORKSPACE}/{SSH_KEY_NAME}"
chmod 600 "{GITHUB_WORKSPACE}/{SSH_KEY_NAME}"

mkdir -p "$HOME/.ssh"
chmod 700 "$HOME/.ssh"
ssh-keyscan -H "{SERVER_HOST}" > "$HOME/.ssh/known_hosts"
chmod 644 "$HOME/.ssh/known_hosts"
"""

    execute_process(cmd)



