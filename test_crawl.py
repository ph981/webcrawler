import unittest
from crawl import *

class TestCrawl(unittest.TestCase):
    cases = [
        ("https://www.boot.dev/blog/path", "www.boot.dev/blog/path"),
        ("https://www.boot.dev/blog/path/", "www.boot.dev/blog/path"),
        ("http://www.boot.dev/blog/path", "www.boot.dev/blog/path"),
        ("http://www.boot.dev/blog/path/", "www.boot.dev/blog/path"),
    ]

    def test_normalize_url(self):
        for input_url, expected in self.cases:
            actual = normalize_url(input_url)
            self.assertEqual(actual, expected)

    def test_get_heading_from_html_basic(self):
        input_body = "<html><body><h1>Test Title</h1></body></html>"
        actual = get_heading_from_html(input_body)
        expected = "Test Title"
        self.assertEqual(actual, expected)

    def test_get_heading_from_html_no_h1(self):
        input_body = "<html><body><h2>Test Title 2</h2></body></html>"
        actual = get_heading_from_html(input_body)
        expected = "Test Title 2"
        self.assertEqual(actual, expected)

    def test_get_heading_from_html_no_h1_or_h2(self):
        input_body = "<html><body><h3>Test Title 3</h3></body></html>"
        actual = get_heading_from_html(input_body)
        expected = "Test Title 3"
        self.assertEqual(actual, expected)

    def test_get_heading_from_html_no_headings(self):
        input_body = "<html><body><div>Test Title</div></body></html>"
        actual = get_heading_from_html(input_body)
        expected = ""
        self.assertEqual(actual, expected)

    def test_get_first_paragraph_from_html_main_priority(self):
        input_body = """<html><body>
            <p>Outside paragraph.</p>
            <main>
                <p>Main paragraph.</p>
            </main>
        </body></html>"""
        actual = get_first_paragraph_from_html(input_body)
        expected = "Main paragraph."
        self.assertEqual(actual, expected)

    def test_get_first_paragraph_from_html_elsewhere(self):
        input_body = """<html><body>
            <p>Outside paragraph.</p>
            <p>Not so main paragraph.</p>
        </body></html>"""
        actual = get_first_paragraph_from_html(input_body)
        expected = "Outside paragraph."
        self.assertEqual(actual, expected)

    def test_get_first_paragraph_from_html_no_p(self):
        input_body = """<html><body>
            <div>Outside paragraph.</div>
            <div>Not so main paragraph.</div>
        </body></html>"""
        actual = get_first_paragraph_from_html(input_body)
        expected = ""
        self.assertEqual(actual, expected)

    def test_get_urls_from_html_absolute(self):
        input_url = "https://crawler-test.com"
        input_body = '<html><body><a href="https://www.google.com"><span>Boot.dev</span></a></body></html>'
        actual = get_urls_from_html(input_body, input_url)
        expected = ["https://www.google.com"]
        self.assertEqual(actual, expected)

    def test_get_urls_from_html_empty(self):
        input_url = "https://crawler-test.com"
        input_body = '<html><body><a href=""><span>Boot.dev</span></a></body></html>'
        actual = get_urls_from_html(input_body, input_url)
        expected = ["https://crawler-test.com"]
        self.assertEqual(actual, expected)

    def test_get_urls_from_html_relative(self):
        input_url = "https://crawler-test.com/news/"
        input_body = '<html><body><a href="/dir/file.html"><span>Boot.dev</span></a></body></html>'
        actual = get_urls_from_html(input_body, input_url)
        expected = ["https://crawler-test.com/dir/file.html"]
        self.assertEqual(actual, expected)

    def test_get_urls_from_html_server_relative(self):
        input_url = "https://crawler-test.com/news/"
        input_body = '<html><body><a href="dir/file.html"><span>Boot.dev</span></a></body></html>'
        actual = get_urls_from_html(input_body, input_url)
        expected = ["https://crawler-test.com/news/dir/file.html"]
        self.assertEqual(actual, expected)

    def test_get_urls_from_html_server_multiple(self):
        input_url = "https://crawler-test.com/news/"
        input_body = '<html><body><a href="dir/file.html">File</a><a href="https://www.google.com">Boot.dev</a></body></html>'
        actual = get_urls_from_html(input_body, input_url)
        expected = ["https://crawler-test.com/news/dir/file.html", "https://www.google.com"]
        self.assertEqual(actual, expected)

    def test_get_images_from_html_relative(self):
        input_url = "https://crawler-test.com/news/"
        input_body = '<html><body><img src="/images/flower.jpg"></body></html>'
        actual = get_images_from_html(input_body, input_url)
        expected = ["https://crawler-test.com/images/flower.jpg"]
        self.assertEqual(actual, expected)

    def test_get_images_from_html_absolute(self):
        input_url = "https://crawler-test.com/news/"
        input_body = '<html><body><img src="https://my.io/images/flower.jpg"></body></html>'
        actual = get_images_from_html(input_body, input_url)
        expected = ["https://my.io/images/flower.jpg"]
        self.assertEqual(actual, expected)

    def test_get_images_from_html_multiple(self):
        input_url = "https://crawler-test.com/news/"
        input_body = '<html><body><img src="https://my.io/images/flower.jpg"><img src="foo.gif"></body></html>'
        actual = get_images_from_html(input_body, input_url)
        expected = ["https://my.io/images/flower.jpg", "https://crawler-test.com/news/foo.gif"]
        self.assertEqual(actual, expected)

    def test_extract_page_data_basic(self):
        input_url = "https://crawler-test.com"
        input_body = """<html><body>
            <h1>Test Title</h1>
            <p>This is the first paragraph.</p>
            <a href="/link1">Link 1</a>
            <img src="/image1.jpg" alt="Image 1">
        </body></html>"""
        actual = extract_page_data(input_body, input_url)
        expected = {
            "url": "https://crawler-test.com",
            "heading": "Test Title",
            "first_paragraph": "This is the first paragraph.",
            "outgoing_links": ["https://crawler-test.com/link1"],
            "image_urls": ["https://crawler-test.com/image1.jpg"],
        }
        self.assertEqual(actual, expected)


if __name__ == "__main__":
    unittest.main()
