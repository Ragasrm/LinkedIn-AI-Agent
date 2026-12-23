"""
Purpose: 
    Manage external research and content enrichment

Responsibilities:
    - Identify source URLs from selected topic content
    - Retrieve external article content
    - Collect relevant and recent reseach information

This module is independ of AI content generation
"""

import requests
from trafilatura import extract
from trafilatura.metadata import extract_metadata

from urllib.parse import urlparse,urljoin

def external_source_urls(blokcs: list[dict])-> list[str]:


    urls=[];

    for block in blokcs:
        for url in block.get("urls",[]):
            parsed_urls = urlparse(url)
            if(parsed_urls.scheme in ("http", 'https') and 
               parsed_urls.hostname):
                urls.append(url)

            # collect URLs form nested blocks
            children = block.get("children",[])

            if children:
                urls.extend(external_source_urls(children))

    # Remove duplicate URLs while processing
    return  list(dict.fromkeys(urls))

def fetch_article(url:str)-> dict:
    """
    purpose:
        Retreive and extract meaningfull content from trusted web page

    Args:
        url: Public article URL
    
    Return:
        Dictionary with meaningfull content and metadata
    """

    # validate URL
    parsed_url =urlparse(url)

    if (parsed_url.scheme not in ("http", "https") or
        not parsed_url.hostname):
        raise ValueError("Invalid article URL")


    # Retrieve webpage HTML
    response = requests.get(url, timeout=20, allow_redirects=False)
    print("[DEBUG] Requested URL:", url)
    print("[DEBUG] Status code", response.status_code)

    # Handle Redirect manually

    if response.status_code in (301,302,303,307,308):

        location = response.headers.get("Location")

        if not location:
            raise ValueError("Redirect location is missing..!")
        # resolve absolute or relative redirect URL
        redirect_url = urljoin(url, location)
        print("[DEBUG] Redirect URL", redirect_url)

        # verify destination manually before proceduing
        approaval = input("Trust and fecth public URL? (y/n): \n")

        if approaval.strip().lower() != "y":
            raise ValueError("Redirect rejected by User")

        # Make a seperate HTTP request

        response = requests.get(
            redirect_url,
            timeout=20,
            allow_redirects=False
        )

        print("[DEBUG] New Status code", response.status_code)

        # Reject redirect during initial implementation
        if 300 <= response.status_code < 400:
            raise ValueError("Additional redirect dectected..!")

    #raise a exception for HTML failure
    response.raise_for_status()

    # Extract meaning full arcticle content
    content = extract(response.text)

    if not content:
        raise ValueError("Unable to extract the article")

    # Extract meta data
    metadata = extract_metadata(
        response.text
    )
    return {
        "url": url,
        "title": metadata.title if metadata else None,
        "author": metadata.author if metadata else None,
        "published_date": metadata.date if metadata else None,
        "content": content
    }