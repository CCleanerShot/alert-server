import importlib
import sys

from pathlib import Path
from typing import Callable

# TODO: this script can fail from a variety of methods, and we should check for all:
# [ ]: The file location of this script changes
# [ ]: Argument format is invalid
# [ ]: Argument values are invalid
# [ ]: The script file has no associated `main` function

def main():
    if sys.argv.__len__() < 3:
        print(f"usage: python scripts/main.py <folder> <script>")
        sys.exit(1)

    folder = sys.argv[1]
    file = sys.argv[2]
    path_root = Path(__file__).resolve().parent
    path_folder = path_root / folder
    path_file =  path_folder / f"{file}.py"

    if not path_folder.exists():
        print(f"The path '{path_folder.relative_to(path_root)}' does not exist!")
        sys.exit(1)

    if not path_file.exists():
        print(f"The script file '{path_file.relative_to(path_root)}' does not exist!")
        sys.exit(1)

    mod = importlib.import_module(f"{folder}.{file}")
    script_main: Callable | None = getattr(mod, "main", None)

    if script_main is None:
        print(f"The script file '{path_file.relative_to(path_root)}' has no main function!")
        sys.exit(1)

    script_main()

if __name__ == "__main__":
    main()