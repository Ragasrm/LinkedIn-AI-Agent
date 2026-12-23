"""
Purpose:
    Independly test external research functionality
"""

import json

from services.research_service import (external_source_urls,fetch_article,search_recent_article)

def main():

    print("**********")

    # sample JSON Blocks

    blocks = [
        {
            "type":"paragraph",
            "content":"Introduction of AI agents",
            "urls":[
                "https://exmaple.com/ai"
            ]
        },
        {
                    "type":"toogle",
                    "content":"Research reference",
                    "children":[
                        {
                                    "type":"paragraph",
                                    "urls":[
                                        "https://exmaple.com/ai"
                                        "https://exmaple.com/reseach"
                                    ]
                                },

                    ]
                   
                }
        ]
    source_urls = external_source_urls(blocks)

    print("Extracted Source URL")

    print(json.dumps(source_urls, indent=4))

    print("Total Unique URLS", len(source_urls))

def test_article_retrieval():
    """
    Verify article retrival and content extraction
    """

   # use a trusted public article for testing
    url = "https://www.python.org/about"

    article = fetch_article(url)

    print(json.dumps(
        article, 
        indent=4,
        ensure_ascii=False
    ))

    print(
        "\nContent Characters",
        len(article["content"])
    )

    pass


def test_search_recent_article():
    """
    Verify the recent techincal article discovery
    """

    query = "Rust language"

    print("\n search recent articles...", flush=True)

    articles = search_recent_article(
        query=query, 
        days=1,
        limit=5
    )

    print("\n Recent Articles...!")

    print(json.dumps(
        articles,
        indent=4,
        ensure_ascii=False
    ))
    
    print("\n Total Articles...!", len(articles))


if __name__ == "__main__":
    # main()
    # test_article_retrieval()
    test_search_recent_article()