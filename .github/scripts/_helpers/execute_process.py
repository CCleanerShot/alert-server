import subprocess
import sys



class ProcessOptions:
    print_stderr: bool
    print_stdout: bool
    exit_on_exitcode: bool

    def __init__(self, print_stderr: bool = True, print_stdout: bool = True, exit_on_exitcode: bool = True) -> None:
        self.print_stderr = print_stderr
        self.print_stdout = print_stdout
        self.exit_on_exitcode = exit_on_exitcode


    
def execute_process(command: str, options: ProcessOptions | None = None) -> subprocess.CompletedProcess[str]:
    cmd = command.strip()
    process = subprocess.run(["bash", "-s"], capture_output=True, input=cmd, text=True)

    if options is None:
        options = ProcessOptions()

    if options.print_stderr == True:
        print(process.stderr)

    if options.print_stdout == True:
        print(process.stdout)

    if options.exit_on_exitcode == True:
        sys.exit(process.returncode)
    
    return process
