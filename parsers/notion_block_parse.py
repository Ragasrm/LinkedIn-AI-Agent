"""
Purpose: 
        Parse and normalize raw notion block data.

Responsibilities:
        - Identify Notion block types.
        - Extract relevant information from Notion block objects.
        - Convert Notion block data into a more usable format.
"""

import json


def parse_block(block: dict) -> dict:
     """
        Parse a Notion block object and return a normalized representation.
    
        Args:
            block (dict): The raw Notion block object.

        Returns:
            dict: contain block metadata, text, URLs

     """

     # Extract block type and content
     block_type = block.get("type");

     # Extract block content based on its type in a safe manner
     block_content = block.get(block_type, {})

     # Initialize a dictionary to hold the parsed block data
     parsed_block = {
          "id": block.get("id"),
          "type": block_type,
          "has_children": block.get("has_children", False),
          "content": None,
          "urls": []
     }

     # extract content and URLs based on block type
     if "rich_text" in block_content:
          parsed_text = parse_rich_text(block_content["rich_text"])
          parsed_block["content"] = parsed_text.get("content")
          parsed_block["urls"] = parsed_text.get("urls")


     # provide example parsed_block with content and URLs for testing
     # parsed_block_example = {
        #      "id": "example_id",
        #      "type": "paragraph",
        #      "has_children": False,
        #      "content": "This is an example paragraph with a link.",
        #      "urls": ["https://example.com"]
        #  }

     return parsed_block


def parse_rich_text(rich_text: list) -> dict:
    """
    Purpose:
            Extract text and embbed URL from a Notion rich text block.

        Args:
            rich_text: dict: The raw Notio`n rich text block object.

        Returns:
            Dictionary containing combined text and URLS

    """

    # extract plain text from rich text items
    text_parts = [item.get("plain_text") for item in rich_text if item.get("plain_text")]

    # extract URLs from rich text items
    urls = [item.get("href") for item in rich_text if item.get("href")]

    return {
        "content": " ".join(text_parts),
        "urls": urls
    }