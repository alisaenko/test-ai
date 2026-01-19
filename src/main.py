import sys
from dotenv import load_dotenv
import click
from modules.supplemental import load_config
from modules.webrequests import article_collection, pw_browser, pw_tab, get_metadata
from modules.storage import db_collection, get_record_id
from openai import OpenAI

load_dotenv()
conf = load_config()

collection = db_collection(conf.db.path, conf.db.collection_name)


@click.group()
def cli():
    """A CLI tool for news collection and querying using ChromaDB."""
    pass


@cli.command()
@click.option('--site', help='Site Sitemap  collecting news articles.', default='bbc')
@click.option('--max-items', '-i', help='Max urls to request.', default=10)
@click.option('--verbose', '-v', help='Set verbose.', is_flag=True, show_default=True, multiple=True)
@click.option('--dry-run', '-n', help='Dry run.', is_flag=True, show_default=True)
def collect(site, max_items, verbose, dry_run):
    """
    Collect news articles from the specified source.
    """
    ai_client = OpenAI()
    click.echo(f"Collecting news articles from: {site}")
    max_items = min(conf.site.max_items, max_items)
    site_conf = getattr(conf.site, site)
    with pw_browser() as browser:
        for url in article_collection(site_conf.sitemap, conf.site.url_locator, max_items, browser):
            if verbose:
                click.echo(url)
            if dry_run:
                continue
            with pw_tab(browser, url) as page:
                locator = page.locator(f"css={site_conf.article_selector}")
                if not locator.count():
                    click.echo(f"Article at {url} is empty.")
                    continue
                text = ' '.join(locator.all_text_contents())
                if len(verbose) > 1:
                    click.echo(text)
                meta = get_metadata(ai_client, conf.openai.model, conf.openai.prompt + text)
                if len(verbose) > 2:
                    click.echo(meta)
                doc_id = get_record_id(url)
                record = {"ids": [doc_id, ], "documents": [text, ], "metadatas": [meta, ]}
                collection.upsert(**record)
            click.echo("Articles saved to ChromaDB.")


@cli.command()
@click.argument('query_text')
@click.option('--max-results', '-i', help='Max results to request.', default=5)
def query(query_text,max_results):
    result = collection.query(
        query_texts=[query_text],
        n_results=max_results
    )

    # print(result['documents'])
    print(result)


if __name__ == '__main__':
    cli()
