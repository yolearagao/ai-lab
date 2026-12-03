import unittest,json
from gemini_service import authorized,build_request
class TestGemini(unittest.TestCase):
    def test_no_password(self): self.assertFalse(authorized('', ''))
    def test_wrong_password(self): self.assertFalse(authorized('wrong','secret'))
    def test_password(self): self.assertTrue(authorized('secret','secret'))
    def test_payload(self): self.assertEqual(json.loads(build_request('texto','resumo'))['documento'],'texto')
    def test_limit(self):
        with self.assertRaises(ValueError): build_request('x'*60001,'resumo')
