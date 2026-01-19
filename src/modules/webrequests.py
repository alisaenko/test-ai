import random
import re

from playwright.sync_api import sync_playwright
from contextlib import contextmanager

MAX_ITEMS = 10


@contextmanager
def pw_browser():
    with sync_playwright() as p:
        try:
            browser = p.chromium.launch()
            yield browser
        finally:
            browser.close()

@contextmanager
def pw_tab(browser, url, timeout=60000):
    page = browser.new_page()
    page.goto(url, timeout=timeout)
    yield page
    page.close()


def article_collection(url, url_locator, max_items, browser):
    """
    Collect news articles from the specified source.
    """
    print(f"Collecting news articles from: {url}")
    page = browser.new_page()
    page.goto(url)

    locator = page.locator(url_locator)
    count = locator.count()
    yield from random.choices(locator.all_text_contents(), k=min(count, max_items))

def get_metadata(client, model_name, prompt):
    """
    Get metadata from the provided text using OpenAI API.
    """
    response = client.responses.create(
        model = model_name,
        input = prompt
    )
    return parse_response(response.output_text)

def parse_response(text):
    """
    Parse the response from OpenAI API and extract relevant metadata.
    """
    pattern='Summary:(?P<summary>.+?)Topics:(?P<topics>.+)'
    result=re.search(pattern, text.replace('\n',' '))
    return  result.groupdict()

