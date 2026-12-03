import unittest
from analyzer import analyze, extract
class TestAnalyzer(unittest.TestCase):
    def test_empty(self):
        with self.assertRaises(ValueError): analyze(' ')
    def test_keywords(self):
        self.assertEqual(analyze('Dados dados dados. Escola.')['keywords'][0],('dados',3))
    def test_limit(self):
        self.assertEqual(len(analyze('A equipe desenvolveu uma plataforma para acompanhar os indicadores da escola. Os professores utilizam os relatórios para planejar atividades de acompanhamento.',1)['summary'].splitlines()),1)
    def test_txt(self):
        self.assertEqual(extract('a.txt','Educação'.encode()),'Educação')
    def test_format(self):
        with self.assertRaises(ValueError): extract('a.exe',b'x')

    def test_fragments(self):
        text='CREDE 03. ferramenta. experiência.\n\nA equipe utiliza ferramentas digitais para organizar os registros escolares de maneira eficiente.'
        self.assertTrue(analyze(text)['summary'].startswith('A equipe'))
    def test_stopwords(self):
        self.assertNotIn('não', dict(analyze('não não não escola escola')['keywords']))
    def test_no_valid_sentence(self):
        self.assertEqual(analyze('CREDE 03. experiência.')['summary'],'')
    def test_wrapped_lines(self):
        self.assertIn('registros escolares',analyze('A equipe utiliza ferramentas digitais para organizar os registros\nescolares de maneira eficiente.')['summary'])
