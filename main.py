import subprocess
import sys
import argparse
import dataclasses as dataclass


@dataclass.dataclass
class InputOptions:
    user_name: str
    env: str


def install_module() -> int:
    call_result = subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'snowflake-connector-python'])
    return call_result

def handler(event, context):
    print(event)

def run_test(inputs: InputOptions) -> None:
    import snowflake.connector as sc
    print(sc.__version__)
    print(f'{inputs.user_name=}')
    print(f'{inputs.env=}')


def inputs() -> InputOptions:
    parser = argparse.ArgumentParser()
    parser.add_argument("--username", help="username")
    parser.add_argument("--env", help="environment")
    args  = parser.parse_args()
    return InputOptions(user_name=args.username, env=args.env)


if __name__ == '__main__':
    installed = install_module()
    if installed != 0:
        print("Installation failed")
        exit(1)
    run_test(inputs())
