import unittest

from homework.hw2.decrypt import decrypt


class TestDecrypt(unittest.TestCase):
    """Класс для тестирования функции decrypt."""
    def setUp(self) -> None:
        """Тестовые данные для теста."""
        self.cases: dict = {
            'абра-кадабра.': 'абра-кадабра',
            'абраа..-кадабра': 'абра-кадабра',
            'абраа..-.кадабра': 'абра-кадабра',
            'абра--..кадабра': 'абра-кадабра',
            'абрау...-кадабра': 'абра-кадабра',
            'абра........': '',
            'абр......a.': 'a',
            '1..2.3': '23',
            '.': '',
            '1.......................': '',
        }

    def test_decrypt(self) -> None:
        """Тестирование функции decrypt."""
        for encrypted, decrypted in self.cases.items():
            with self.subTest(encrypted=encrypted):
                self.assertTrue(decrypt(encrypted) == decrypted)
