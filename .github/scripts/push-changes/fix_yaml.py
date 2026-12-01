# TODO: this script can fail from a variety of methods, and we should check for all:
# [X]: The listed '$' value is invalid
# [ ]: An invalid '$' appears

import os
import re
import sys


def main():
    file_path = "config/server.yml"

    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read()
        lines = text.splitlines()

    result = []

    def replace(match: re.Match[str]) -> str:
        item = match.groups()[0]
        env = os.environ.get(item, None)

        if env is None:
            print(f"Missing ENV for requested variable of {item}")
            sys.exit(1)

        return env
    
    for i in range(lines.__len__()):
        line = lines[i]

        if i < 2:
            result.append(line)
            continue
    
        if not line.__contains__("$"):
            result.append(line)
            continue

        matches = re.sub(r"\$([A-z0-9]+)", replace, line)
        result.append(matches)

    result = "\n".join(result)

    with open(file_path, "w", encoding="utf-8") as file:
        file.write(result)



        