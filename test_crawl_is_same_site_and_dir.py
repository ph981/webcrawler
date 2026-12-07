import unittest
from crawl import is_same_site_and_dir

class TestCrawl(unittest.TestCase):

    def test_true_for_same_dir_url(self):
        base = "https://learnwebscraping.dev/practice/ecommerce/"
        current = "https://learnwebscraping.dev/practice/ecommerce/"
        self.assertTrue(is_same_site_and_dir(base, current))

    def test_true_for_same_file_url(self):
        base = "https://learnwebscraping.dev/practice/ecommerce/index.html"
        current = "https://learnwebscraping.dev/practice/ecommerce/index.html"
        self.assertTrue(is_same_site_and_dir(base, current))

    def test_true_for_file_in_dir(self):
        base = "https://learnwebscraping.dev/practice/ecommerce/"
        current = "https://learnwebscraping.dev/practice/ecommerce/other.html"
        self.assertTrue(is_same_site_and_dir(base, current))

    def test_true_for_file_in_common_dir(self):
        base = "https://learnwebscraping.dev/practice/ecommerce/index.html"
        current = "https://learnwebscraping.dev/practice/ecommerce/other.html"
        self.assertTrue(is_same_site_and_dir(base, current))

    def test_true_for_file_in_subdir(self):
        base = "https://learnwebscraping.dev/practice/ecommerce/"
        current = "https://learnwebscraping.dev/practice/ecommerce/sub/index.html"
        self.assertTrue(is_same_site_and_dir(base, current))

    def test_false_for_diff_protocol(self):
        base = "https://learnwebscraping.dev/practice/"
        current = "http://learnwebscraping.dev/practice/"
        self.assertFalse(is_same_site_and_dir(base, current))

    def test_false_for_diff_hostname(self):
        base = "https://learnwebscraping.dev/practice/"
        current = "https://learn-expert-webscraping.dev/practice/"
        self.assertFalse(is_same_site_and_dir(base, current))

    def test_false_for_file_diff_dir(self):
        base = "https://learnwebscraping.dev/practice/ecommerce/index.html"
        current = "https://learnwebscraping.dev/practice/other/index.html"
        self.assertFalse(is_same_site_and_dir(base, current))
