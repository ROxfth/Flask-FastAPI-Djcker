import subprocess


def process_count(username: str) -> list[str]:
    """
    Количество процессов, запущенных из-под текущего пользователя username.
    :param username: str - имя пользователя
    :return: list[str] - список всех процессов запущенных пользователем
    """
    process: str = subprocess.check_output(['ps', '-u', username, '-o', 'pid']).decode('utf-8')
    return process.strip().split('\n')[1:]


def total_memory_usage(root_pid: int) -> float:
    """
    Суммарное потребление памяти древа процессов с корнем root_pid в процентах.
    :param root_pid: int - pid корневого процесса
    :return: float - суммарное потребление памяти древа процессов
    """
    process: subprocess.CompletedProcess[bytes] = subprocess.run(
        ['ps', '--ppid', str(root_pid), '-o', '%mem='], capture_output=True
    )
    process_output: list[str] = process.stdout.decode().splitlines()
    return sum([float(i) for i in process_output])


if __name__ == '__main__':
    user_name: str = "mrm"
    pid: int = int(process_count(user_name)[0].lstrip())
    print(f'У пользователя {user_name} - {len(process_count(user_name))} процесса(ов).')
    print(f'Суммарное потребление памяти древа процессов с корнем {pid} составляет {total_memory_usage(pid)}%.')
