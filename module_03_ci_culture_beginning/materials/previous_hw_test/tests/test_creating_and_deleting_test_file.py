import os
import unittest


class CreatingAndDeletingTestFile(unittest.TestCase):
    def setUp(self):
        text_file = open('text_file.txt', 'w')
        self.text = text_file.read()

    def test_empty_file(self):
        pass

    def tearDown(self):
        self.text_file.close()
        os.remove('text_file.txt')
