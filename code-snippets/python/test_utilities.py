import unittest
from utilities import slugify, chunked, toy_retrieve, overall_band

class TestUtilities(unittest.TestCase):
    def test_slugify(self):
        self.assertEqual(slugify('Hello, Code Nagar!'), 'hello-code-nagar')
    def test_chunked(self):
        self.assertEqual(chunked([1,2,3,4,5], 2), [[1,2],[3,4],[5]])
    def test_retrieve(self):
        docs = ['emergency fund basics', 'present simple grammar']
        self.assertEqual(toy_retrieve('emergency fund', docs), ['emergency fund basics'])
    def test_band(self):
        self.assertEqual(overall_band(7.5, 7.0, 6.5, 7.0), 7.0)

if __name__ == '__main__':
    unittest.main()
