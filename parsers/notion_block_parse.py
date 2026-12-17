"""
Purpose: 
        Parse and normalize raw notion block data.

Responsibilities:
        - Identify Notion block types.
        - Extract relevant information from Notion block objects.
        - Convert Notion block data into a more usable format.
"""


def parse_block(block: dict) -> dict:
     """
        Purpose:
            Normalize  raw Notion block data into a structured format.
        
        Responsibilities:
            - Extract common block properties such as ID, type, and children status.
            - Extract rich text content and URLs from the block if available.
            - Handle type-specific block properties and content extraction.

    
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
          "urls": [],
          "metadata": {}
     }

     # Handle common rich text content
     if "rich_text" in block_content:
          parsed_text = parse_rich_text(block_content["rich_text"])
          parsed_block["content"] = parsed_text.get("content")
          parsed_block["urls"] = parsed_text.get("urls")

     # Handle Child Page block type
     if block_type == "child_page":
          parsed_block["content"] = block_content.get("title")
          parsed_block["metadata"]["child_page_id"] = block.get("id")

     # Handle mathematical equation block type
     elif block_type == "equation":
            parsed_block["content"] = block_content.get("expression")

     # Handle Code block type
     elif block_type == "code":
            parsed_block["metadata"]["language"] = block_content.get("language")
    
     # handle Todo block type
     elif block_type == "to_do":
            parsed_block["metadata"]["checked"] = block_content.get("checked")

    
     # provide example parsed_block with content and URLs for testing
     # parsed_block_example = {
        #      "id": "example_id",
        #      "type": "paragraph",
        #      "has_children": False,
        #      "content": "This is an example paragraph with a link.",
        #      "urls": ["https://example.com"]
        #      "metadata": {
        #       "additional_info": "Example metadata"
        #       }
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