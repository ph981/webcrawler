from bs4 import BeautifulSoup, Tag
from typing import TypedDict
from urllib.parse import urljoin, urlparse


class PageData(TypedDict):
    url: str
    heading: str
    first_paragraph: str
    outgoing_links: list[str]
    image_urls: list[str]


def normalize_url(url: str) -> str:
    if url.startswith("http://"): url = url[7:]
    if url.startswith("https://"): url = url[8:]
    return url.rstrip("/")


def get_heading_from_html(html: str) -> str:
    soup = BeautifulSoup(html, 'html.parser')
    tags = ["h1", "h2", "h3", "h4", "h5", "h6"]
    for tag in tags:
        found = soup.find(tag)
        if found: return found.contents[0]
    return ""


def get_first_paragraph_from_html(html: str) -> str:
    soup = BeautifulSoup(html, 'html.parser')
    found_m = soup.find("main")
    found_p = None
    if found_m:
        found_p = found_m.find("p")
    if not found_p:
        found_p = soup.find("p")
    return found_p.contents[0] if found_p else ""


def get_urls_from_html(html: str, url: str) -> list:
    soup = BeautifulSoup(html, 'html.parser')
    out = []
    for a in soup.find_all("a"):
        out.append(a.get("href"))
    return make_abs_url_list(url, out)


def get_images_from_html (html: str, url: str) -> list:
    soup = BeautifulSoup(html, 'html.parser')
    out = []
    for a in soup.find_all("img"):
        out.append(a.get("src"))
    return make_abs_url_list(url, out)


def make_abs_url_list(base_url: str, urls: list) -> list:
    out = []
    for rel in urls:
        out.append(urljoin(base_url, rel))
    return out


def extract_page_data(body: str, url: str) -> PageData:
    return {
        "url": url,
        "heading": get_heading_from_html(body),
        "first_paragraph": get_first_paragraph_from_html(body),
        "outgoing_links": get_urls_from_html(body, url),
        "image_urls": get_images_from_html(body, url),
    }


def is_same_site_and_dir(base_url: str, curr_url: str) -> bool:
    b = urlparse(base_url)
    c = urlparse(curr_url)

    if (b.scheme.lower(), b.netloc.lower()) != (c.scheme.lower(), c.netloc.lower()):
        return False

    dir_b = b.path if b.path.endswith("/") else b.path.rsplit("/", 1)[0] + "/"
    path_c = c.path if c.path.startswith("/") else "/" + c.path

    return path_c.startswith(dir_b)


some_html = """
<!DOCTYPE html>
<html lang="en">
<head>
	<meta charset="utf-8" />
	<title>HTML 5 Skeleton</title>
</head>
<body>
	<img src="logos/red.gif" alt="Our Site Logo" />
	<h1>Hello World!</h1>
	<h2>Second Choice</h2>
	<h3>Third Option</h3>
	<p><a href="https://www.google.com">Google</a></p>
	<div><a href="pages/page2.html">Page 2</a></p>
	<img src="/images/today.jpg" alt="Child smiling" />
</body>
</html>
"""

if __name__ == "__main__":
    result = get_images_from_html(some_html, "https://fakesite.com/news/index.html")
    print(result)
