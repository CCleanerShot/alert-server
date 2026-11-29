# TODO: this script can fail from a variety of methods, and we should check for all:
# [ ]: Docker is not running
# [ ]: `ntfy`'s image no longer exists
# [ ]: Port 80 is already used

from _helpers.execute_process import execute_process



def main():
    cmd = \
"""
docker pull binwiederhier/ntfy
docker run -p 80:80 -it binwiederhier/ntfy serve
"""

    processes = execute_process(cmd)