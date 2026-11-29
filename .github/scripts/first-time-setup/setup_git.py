# TODO: this script can fail from a variety of methods, and we should check for all:
# [ ]: The server is not ubuntu-based (only writing compatability for such)

from _helpers.execute_process import execute_process


def main():
    cmd = \
"""
sudo apt update && sudo apt install -y git
"""

    process = execute_process(cmd)