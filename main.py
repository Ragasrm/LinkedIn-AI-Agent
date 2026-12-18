"""
Purpose: 
        This file is the entry point for the LinkedIn AI Agent application. 
        It initializes the necessary components and starts the application.

Responsibilities:
        - Load environment variables from the .env file.
        - Initialize the Notion API client with the provided API key and page ID.
        - Retrieve and process data from the specified Notion page.

"""

import json
import os
from dotenv import load_dotenv

# module import
from notion_client import Client

# service import 
from services.notion_service import fetch_nested_blocks

# 
from processors.topic_processor import (extract_topic, select_topic, extract_content)

import traceback


def main():
    # Load environment variables from .env file
    load_dotenv()

    # Retrieve Notion API key and page ID from environment variables
    api_token = os.getenv("NOTION_API_KEY")
    page_id = os.getenv("NOTION_PAGE_ID")

    # Check if the API key and page ID are provided
    if not api_token or not page_id:
        raise ValueError("Notion API key and page ID must be set in the .env file.")

    # Initialize the Notion client
    notion = Client(auth=api_token)

    # Child_page 
    child_pages = [];


    # Retrieve data from the specified Notion page
    try:

        # 
        blocks = fetch_nested_blocks(notion, page_id)

        # Extract available topics
        topics = extract_topic(blocks)

        # select an indivial topics
        selected_topics = select_topic(topics)


        # stop execution if no topic is selected
        if selected_topics is None:
            print("No topic selected. Existing..!")
            return


        # Extract content form selected topics
        # extracted_content =extract_content(
        #     selected_topics["blocks"]
        # )
        # verify the selected topics
        print("\nExtracted Content:")
        print(json.dumps(
            selected_topics, 
            indent=4, 
            ensure_ascii=False
        ))



        #blocks = notion.blocks.children.list(block_id=page_id)

        #blocks = fetch_nested_blocks(notion, page_id)
        # print("Successfully retrieved data from Notion page:")
        

        # the parse_block function with the retrieved blocks
        # parsed_blocks = [parse_block(block) for block in blocks["results"]]
        # print(json.dumps(parsed_blocks, indent=4))



        # Extract child pages from the retrieved blocks
        # for block in blocks["results"]:
        #     if block["type"] == "child_page":
        #         child_pages.append({
        #             "id": block["id"],
        #             "title": block["child_page"]["title"]
        #         })

        # print(json.dumps(child_pages, indent=4))

        # child_page_cotent = notion.blocks.children.list(block_id=child_pages[0]["id"])
        #print(json.dumps(child_page_cotent, indent=4))

    except Exception as e:
        # print(f"An error occurred while retrieving data from Notion: {e}")
        traceback.print_exc()


if __name__ == "__main__":
    main()
    
