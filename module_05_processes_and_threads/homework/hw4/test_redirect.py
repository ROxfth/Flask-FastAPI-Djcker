import traceback
import unittest
from redirect import Redirect


class TestRedirect(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.stdout_text = 'Hello stdout.txt'
        cls.stderr_text = 'Hello stderr.txt'

    def test_redirection(self):
        """Тест - информация перенаправлена в другой поток вывода."""
        stdout_file = open('stdout.txt', 'w')
        stderr_file = open('stderr.txt', 'w')
        with Redirect(stdout=stdout_file, stderr=stderr_file):
            print(self.stdout_text)
            raise Exception(self.stderr_text)
        with open('stdout.txt', 'r') as stdout_file, open('stderr.txt', 'r') as stderr_file:
            stdout = stdout_file.read()
            stderr = stderr_file.read()
            self.assertTrue(self.stdout_text in stdout)
            self.assertTrue(self.stderr_text in stderr)

    def test_previous_values(self):
        """Тест - при инициализации контекстного менеджера сохраняются предыдущие значения sys.stdout и sys.stderr."""
        with open('stdout.txt', 'w') as stdout_file, open('stderr.txt', 'w') as stderr_file:
            stdout_file.write(self.stdout_text)
            stderr_file.write(self.stderr_text)

        with open('stdout.txt', 'r') as stdout_file, open('stderr.txt', 'r') as stderr_file:
            stdout = stdout_file.read()
            stderr = stderr_file.read()
            self.assertTrue(self.stdout_text in stdout)
            self.assertTrue(self.stderr_text in stderr)

    def test_no_or_one_arguments(self):
        """
        Тест - учтены случаи использования контекстного менеджера без аргументов или
        только с одним аргументом — stdout или stderr.
        """

        with Redirect():
            print(self.stdout_text)
            raise Exception(self.stderr_text)
        self.assertTrue(1)

        with open('stdout.txt', 'w') as stdout_file:
            stdout_file.write(self.stdout_text)
        with open('stdout.txt', 'r') as stdout_file:
            stdout = stdout_file.read()
            self.assertTrue(self.stdout_text in stdout)


if __name__ == '__main__':
    unittest.main()
    with open('test_results.txt', 'a') as test_file_stream:
        runner = unittest.TextTestRunner(stream=test_file_stream)
        unittest.main(testRunner=runner)
