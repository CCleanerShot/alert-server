import subprocess

from _helpers.execute_process import execute_process, ProcessOptions
from _helpers.get_envs import get_envs

def send_ssh(command: str, logging: bool = True, options: ProcessOptions | None = None) -> subprocess.CompletedProcess[str]:
    envs = get_envs()

    GITHUB_WORKSPACE = envs["GITHUB_WORKSPACE"]
    SERVER_HOST = envs["SERVER_HOST"]
    SERVER_HOST = envs["SERVER_HOST"]
    SSH_KEY_NAME = envs["SSH_KEY_NAME"]
    SSH_USER = envs["SSH_USER"]

    cmd = \
f"""
ssh -i "{GITHUB_WORKSPACE}/{SSH_KEY_NAME}" -o IdentitiesOnly=yes -o BatchMode=yes "{SSH_USER}@{SERVER_HOST}" 'bash -s' << 'EOF'
{command.strip()}
EOF
"""

    process = execute_process(cmd, logging, options)
    return process