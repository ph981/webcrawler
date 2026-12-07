import asyncio
import sys
from async_crawler import crawl_site_async
from json_report import write_json_report


async def main():
    if len(sys.argv) == 1:
        print("no website provided")
        exit(1)
    if len(sys.argv) > 4:
        print("too many arguments provided")
        exit(1)
    url = sys.argv[1]
    concurrency = int(sys.argv[2]) if len(sys.argv) >= 3 else 1
    max_pages = int(sys.argv[3]) if len(sys.argv) >= 4 else 10
    print(f"starting crawl of: {url}")
    page_data = await crawl_site_async(url, max_pages, concurrency)
    write_json_report(page_data)


def print_report(page_data: dict):
    counts = {
        "pages": len(page_data),
        "links": 0,
        "images": 0,
    }
    for (key, page) in page_data.items():
        counts["links"] += len(page["outgoing_links"])
        counts["images"] += len(page["image_urls"])

    print("------------------------------------------------------------")
    print(f"{counts["pages"]} distinct pages crawled")
    print(f"{counts["links"]} links on pages")
    print(f"{counts["images"]} images on pages")
    print("------------------------------------------------------------")

    for key, page in page_data.items():
        print(key)
        print("------------------------------------------------------------")
        print("Links:")
        for ln in page["outgoing_links"]:
            print(f" - {ln}")
        print("Images:")
        for im in page["image_urls"]:
            print(f" - {im}")
        print("------------------------------------------------------------")



if __name__ == "__main__":
    asyncio.run(main())
