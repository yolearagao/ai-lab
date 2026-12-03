import unittest
from analyzer import analyze, extract
class TestAnalyzer(unittest.TestCase):
    def test_empty(self):
        with self.assertRaises(ValueError): analyze(' ')
    def test_keywords(self):
        self.assertEqual(analyze('Dados dados dados. Escola.')['keywords'][0],('dados',3))
    def test_limit(self):
        self.assertEqual(len(analyze('Primeira frase. Segunda frase.',1)['summary'].splitlines()),1)
    def test_txt(self):
        self.assertEqual(extract('a.txt','Educação'.encode()),'Educação')
    def test_format(self):
        with self.assertRaises(ValueError): extract('a.exe',b'x')
