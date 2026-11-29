import subprocess

def execute_process(command: str) -> subprocess.CompletedProcess[str]:
    cmd = command.strip().split(" ")
    process = subprocess.run(cmd, capture_output=True, text=True)
    return process
