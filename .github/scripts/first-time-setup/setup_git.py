# TODO: this script can fail from a variety of methods, and we should check for all:
# [ ]: The server is not ubuntu-based (only writing compatability for such)

from _helpers.send_ssh import send_ssh


def main():
    cmd = \
"""
apt update && apt install -y git
"""

    send_ssh(cmd)