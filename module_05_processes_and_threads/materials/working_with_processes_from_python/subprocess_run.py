import shlex
import subprocess


def run_program():
    res = subprocess.run(['python', 'test_program.py'], input=b'some input\notherinput')
    print(res)
    # com = """$ curl -i -H "Accept: application/json" -X GET, 'https://api.ipify.org?format=json'"""
    # res2 = subprocess.run(['$ curl -i -H "Accept: application/json" -X GET', 'https://api.ipify.org?format=json'])
    # print(res2)


if __name__ == '__main__':
    run_program()
