"""
Иногда возникает необходимость перенаправить вывод в нужное нам место внутри программы по ходу её выполнения.
Реализуйте контекстный менеджер, который принимает два IO-объекта (например, открытые файлы)
и перенаправляет туда стандартные потоки stdout и stderr.

Аргументы контекстного менеджера должны быть непозиционными,
чтобы можно было ещё перенаправить только stdout или только stderr.
"""
import sys
import traceback
from types import TracebackType
from typing import Type, Literal, IO


class Redirect:
    """
    Реализуйте контекстный менеджер, который принимает два IO-объекта и перенаправляет туда стандартные
    потоки stdout и stderr.
    """
    def __init__(self, stdout: IO = None, stderr: IO = None) -> None:
        """
        Инициализация контекстного менеджера.
        :param stdout: - поток вывода
        :param stderr: - поток ошибок
        """
        self.stdout = stdout
        self.stderr = stderr
        self.old_stdout = sys.stdout
        self.old_stderr = sys.stderr

    def __enter__(self) -> None:
        """Метод входа в контекстный менеджера."""
        sys.stdout = self.stdout or self.old_stdout
        sys.stderr = self.stderr or self.old_stderr

    def __exit__(
            self,
            exc_type: Type[BaseException] | None,
            exc_val: BaseException | None,
            exc_tb: TracebackType | None
    ) -> Literal[True] | None:
        """
        Метод выхода из контекстного менеджера.
        :param exc_type: - класс ошибки
        :param exc_val: - тип ошибки
        :param exc_tb: - информация об ошибке
        """
        if self.stdout:
            self.stdout.close()

        sys.stderr.write(traceback.format_exc())
        if self.stderr:
            self.stderr.close()

        sys.stdout = self.old_stdout
        sys.stderr = self.old_stderr

        return True


if __name__ == '__main__':
    print('Hello stdout')
    stdout_file = open('stdout.txt', 'w')
    stderr_file = open('stderr.txt', 'w')

    with Redirect(stdout=stdout_file, stderr=stderr_file):
        print('Hello stdout.txt')
        raise Exception('Hello stderr.txt')

    print('Hello stdout again')
    raise Exception('Hello stderr')
