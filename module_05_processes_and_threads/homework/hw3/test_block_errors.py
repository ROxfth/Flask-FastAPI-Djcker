import unittest
from block_errors import BlockErrors


class TestBlockErrors(unittest.TestCase):
    def test_no_error(self):
        """Тест - ошибка отсутствует."""
        err_types = {ZeroDivisionError, TypeError}
        with BlockErrors(err_types):
            a = 1 / 0
        self.assertTrue(1)

    def test_error_ignored(self):
        """Тест - ошибка игнорируется."""
        with self.assertRaises(TypeError):
            err_types = {ZeroDivisionError}
            with BlockErrors(err_types):
                a = 1 / '0'

    def test_error_is_thrown_above(self):
        """Тест - ошибка прокидывается выше."""
        with BlockErrors({TypeError}):
            with self.assertRaises(TypeError):
                with BlockErrors({ZeroDivisionError}):
                    a = 1 / '0'

    def test_error_ignored_in_external_block(self):
        """Тест - ошибка прокидывается выше во внутреннем блоке и игнорируется во внешнем."""
        with self.assertRaises(TypeError):
            with BlockErrors({ZeroDivisionError}):
                a = 1 / '0'

    def test_child_errors_ignored(self):
        """Тест - дочерние ошибки игнорируются"""
        err_types = {Exception}
        with BlockErrors(err_types):
            a = 1 / '0'
        self.assertTrue(1)


if __name__ == '__main__':
    unittest.main()
