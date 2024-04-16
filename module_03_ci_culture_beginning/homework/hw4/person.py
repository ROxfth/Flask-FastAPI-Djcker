import datetime


class Person:
    """Класс для получения данных о человеке."""
    def __init__(self, name: str, year_of_birth: int, address: str = '') -> None:
        """Инициализация данных класса."""
        self._check_is_str(name)
        self._check_is_str(address)
        self._check_is_int(year_of_birth)
        self.name: str = name
        self.yob: int = year_of_birth
        self.address: str = address

    def get_age(self) -> int:
        """Расчет возраста."""
        now: datetime.datetime = datetime.datetime.now()
        return now.year - self.yob

    def get_name(self) -> str:
        """Получение имени."""
        return self.name

    def set_name(self, name: str) -> None:
        """Изменение имени."""
        self._check_is_str(name)
        self.name = name

    def set_address(self, address: str) -> None:
        """Изменение адреса."""
        self._check_is_str(address)
        self.address = address

    def get_address(self) -> str:
        """Получение адреса."""
        return self.address

    def is_homeless(self) -> bool:
        """
        returns True if address is not set, false in other case
        """
        return self.address == ''

    @staticmethod
    def _check_is_str(value: str) -> None:
        """Проверка значения как строка."""
        if not isinstance(value, str):
            raise TypeError('Значение не является строкой.')

    @staticmethod
    def _check_is_int(value: int) -> None:
        """Проверка значения как число."""
        if not isinstance(value, int):
            raise TypeError('Значение не является числом.')
