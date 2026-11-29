from _helpers.execute_process import execute_process
from _helpers.send_ssh import send_ssh

def main():
    cmd = \
"""
echo "test" >> test.txt
"""

    process = send_ssh(cmd)