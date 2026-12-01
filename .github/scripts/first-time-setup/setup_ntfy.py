# TODO: this script can fail from a variety of methods, and we should check for all:
# [ ]: Docker is not running
# [ ]: `ntfy`'s image no longer exists
# [ ]: Port 80 is already used

from _helpers.get_envs import get_envs
from _helpers.send_ssh import send_ssh



def main():
    envs = get_envs()

    SERVER_NAME = envs['SERVER_NAME']

    cmd = \
f"""
docker pull binwiederhier/ntfy
docker run --name {SERVER_NAME} -p 80:80 -v /etc/ntfy:/etc/ntfy -v /var/cache/ntfy:/var/cache/ntfy -d binwiederhier/ntfy serve
mkdir -p /etc/ntfy
"""

    send_ssh(cmd)