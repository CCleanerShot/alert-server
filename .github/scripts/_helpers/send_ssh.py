import subprocess

from _helpers.execute_process import execute_process
from _helpers.get_envs import get_envs


def send_ssh(command: str) -> subprocess.CompletedProcess[str]:
    envs = get_envs()

    SERVER_HOST = envs["SERVER_HOST"]
    SERVER_HOST = envs["SERVER_HOST"]
    SSH_KEY_NAME = envs["SSH_KEY_NAME"]
    SSH_USER = envs["SSH_USER"]

    cmd = \
f"""
ssh -i "~/.ssh/{SSH_KEY_NAME}" "{SSH_USER}@{SERVER_HOST}" 'bash -s' << 'EOF'
{command}
EOF
"""

    process = execute_process(cmd)
    return process