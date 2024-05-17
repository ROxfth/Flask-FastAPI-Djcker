"""
Реализуйте контекстный менеджер, который будет игнорировать переданные типы исключений, возникающие внутри блока with.
Если выкидывается неожидаемый тип исключения, то он прокидывается выше.
"""

from typing import Any, Collection, Literal, Type
from types import TracebackType


class BlockErrors:
    """
    Контекстный менеджер, который будет игнорировать переданные типы исключений, возникающие внутри блока with.
    """
    def __init__(self, errors: Collection) -> None:
        """
        Инициализация контекстного менеджера.
        :param errors: - игнорируемое исключение
        """
        self.errors: Collection = errors

    def __enter__(self) -> Any:
        """Метод входа в контекстный менеджера."""
        return self

    def __exit__(
            self,
            exc_type: Type[BaseException] | None,
            exc_val: BaseException | None,
            exc_tb: TracebackType | None
    ) -> Literal[True] | None:
        """Метод выхода из контекстного менеджера."""
        if exc_type and issubclass(exc_type, tuple(self.errors)):
            return True


# if __name__ == '__main__':
    # err_types = {ZeroDivisionError, TypeError}
    # with BlockErrors(err_types):
    #     a = 1 / 0
    # print('Выполнено без ошибок')

    # err_types = {ZeroDivisionError}
    # with BlockErrors(err_types):
    #     a = 1 / '0'
    # print('Выполнено без ошибок')

    # outer_err_types = {TypeError}
    # with BlockErrors(outer_err_types):
    #     inner_err_types = {ZeroDivisionError}
    #     with BlockErrors(inner_err_types):
    #         a = 1 / '0'
    #     print('Внутренний блок: выполнено без ошибок')
    # print('Внешний блок: выполнено без ошибок')

    # err_types = {Exception}
    # with BlockErrors(err_types):
    #     a = 1 / '0'
    # print('Выполнено без ошибок')
