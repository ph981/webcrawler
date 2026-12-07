import aiohttp
import asyncio
from urllib.parse import urlparse
from crawl import is_same_site_and_dir, normalize_url, extract_page_data


async def crawl_site_async(url: str, max_pages: int=2, max_concurrency: int=1) -> dict:
    async with AsyncCrawler(url, max_pages, max_concurrency) as c:
        return await c.crawl(url)


class AsyncCrawler:
    def __init__(
        self,
        base_url: str,
        max_pages: int,
        max_concurrency: int,
    ):
        self.base_url = base_url
        self.base_domain = urlparse(base_url).netloc
        self.max_concurrency = max_concurrency
        self.max_pages = max_pages

        self.page_data = dict()
        self.visited = set()
        self.all_tasks = set()
        self.should_stop = False
        self.lock = asyncio.Lock()
        self.semaphore = asyncio.Semaphore(max_concurrency)
        self.session = None

    async def __aenter__(self):
        self.session = aiohttp.ClientSession(headers={"User-Agent": "BootCrawler/1.0"})
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.session.close()

    async def crawl(self, url: str) -> dict:
        await self.crawl_page(url, url)
        return self.page_data

    async def crawl_page(self, base_url: str, current_url: str):
        if self.should_stop: return
        if not is_same_site_and_dir(base_url, current_url): return
        url_key = normalize_url(current_url)
        if not await self.add_page_visit(url_key): return

        async with self.semaphore:
            try:
                self.all_tasks.add(url_key)
                html = await self.get_html(current_url)
            finally:
                self.all_tasks.remove(url_key)
                print(f"visited> {url_key}")

        page = extract_page_data(html, current_url)
        self.page_data[url_key] = page
        tasks = []
        for url in page["outgoing_links"]:
            tasks.append(asyncio.create_task(self.crawl_page(base_url, url)))

        await asyncio.gather(*tasks)

    async def add_page_visit(self, normalized_url) -> bool:
        if self.should_stop:
            return False

        if len(self.visited) >= self.max_pages:
            self.should_stop = True
            print(f"Reached maximum number of pages to crawl. {self.max_pages}")
            return False

        async with self.lock:
            if normalized_url in self.visited:
                return False

            self.visited.add(normalized_url)
            return True

    async def get_html(self, url: str) -> str:
        async with self.session.get(url) as resp:
            assert resp.status == 200
            content_type = resp.headers.get('content-type')
            assert content_type and content_type.startswith("text/html")
            return await resp.text()
