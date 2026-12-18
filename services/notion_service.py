"""
Purpose: 
        Manage communication with the Notion API.

Responsibilities:
        - Retrieve Notion blocks.
        - Retrive nested block content recursively.
"""
from notion_client import Client
from parsers.notion_block_parse import parse_block
import json

def fetch_all_blocks(notion_client, block_id) -> list[dict]:
    """
    Recursively fetch nested blocks for a given block ID.

    Args:
        notion_client (Client): The Notion API client.
        block_id (str): The ID of the block to fetch nested blocks for.
    """
    all_blocks = []
    cursor = None

    while True:
        # prepare API request parameter
        params = {
            "block_id": block_id,
            "page_size": 100
        }

        # continue from the previouse reponse cursor
        if cursor:
            params["start_cursor"] = cursor

        response = notion_client.blocks.children.list(**params)

        # Collect blocks from the current response
        all_blocks.extend(response["results"])

        # stop when all blocks are retrived
        if not response["has_more"]:
            break

        cursor = response["next_cursor"]
    return all_blocks


def fetch_nested_blocks(notion_client, block_id) -> list[dict]:
    """
    Recursively fetch nested blocks for a given block ID.

    Args:
        notion_client (Client): The Notion API client.
        block_id (str): The ID of the block to fetch nested blocks for.
    """
    response = fetch_all_blocks(notion_client, block_id)
    parsed_blocks = [];
    print("-"*50)
    print(json.dumps(
                response, 
                indent=4)
                )

    for block in response:
        
        parsed_block = parse_block(block)

        # Initialize nested content
        parsed_block["children"] = []

        # Retrive nested block, excluding child page

        if(block.get("has_children", False)):
            parsed_block["children"] = fetch_nested_blocks(notion_client, block["id"])

        parsed_blocks.append(parsed_block)

    return parsed_blocks


