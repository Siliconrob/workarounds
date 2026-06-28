import random
import subprocess
import sys
import argparse
import dataclasses as dataclass
from itertools import groupby
from typing import Any


@dataclass.dataclass
class InputOptions:
    user_name: str
    env: str


@dataclass.dataclass
class UnusualData:
    group_id: str
    user_id: str
    org_id: str
    unique_data: str

    @property
    def bucket(self) -> str:
        return f'{self.group_id}{self.user_id}{self.org_id}'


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


def experiment_one() -> None:
    installed = install_module()
    if installed != 0:
        print("Installation failed")
        exit(1)
    run_test(inputs())

def random_user_id() -> str:
    return ''.join(random.choices(['A', 'B', 'C', 'D', 'E'], k=4))

def experiment_two() -> None:

    records = []
    for org in [random_user_id(), random_user_id()]:
        for group in [random_user_id(), random_user_id()]:
            for user in [random_user_id(), random_user_id()]:
                for _ in range(2):
                    records.append(UnusualData(group_id=group, user_id=user, org_id=org, unique_data=random_user_id()))

    for k, v in groupby(records, lambda z: z.bucket):
        print(f'{k=} {len(list(v))}')

    new_records: dict[str, list[UnusualData]] = {}
    for record in records:
        new_records.setdefault(record.bucket, list(filter(lambda z: z.bucket == record.bucket, records)))

    for group, entries in new_records.items():
        print(f'{group=} {len(entries)}')


if __name__ == '__main__':
    experiment_two()


