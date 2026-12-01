# TODO: this script can fail from a variety of methods, and we should check for all:
# [ ]: `ntfy` cannot be restarted, because designated port is now taken
# [X]: `ntfy` cannot be restarted, because the image is gone
# [ ]: `ntfy` cannot be restarted, for unknown reasons

from _helpers.get_envs import get_envs
from _helpers.send_ssh import send_ssh


def main():
    envs = get_envs()

    SERVER_NAME = envs["SERVER_NAME"]

    cmd = \
f"""
docker rm -f {SERVER_NAME}
docker run --name {SERVER_NAME} -p 80:80 -v /etc/ntfy:/etc/ntfy -v /var/cache/ntfy:/var/cache/ntfy -d binwiederhier/ntfy serve
"""

    send_ssh(cmd)