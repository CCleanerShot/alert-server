import os
import sys

from _helpers.get_envs import CurrentEnvironment


def main():
    keys = CurrentEnvironment.__annotations__

    for key in keys:
        value = os.environ.get(key)

        if value is None:
            print(f"Failed to load ENV: {key}")
            sys.exit(1)