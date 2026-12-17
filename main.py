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
from notion_client import Client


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

    # Retrieve data from the specified Notion page
    try:
        page_data = notion.pages.retrieve(page_id=page_id)
        print("Successfully retrieved data from Notion page:")
        print(json.dumps(page_data, indent=4))
    except Exception as e:
        print(f"An error occurred while retrieving data from Notion: {e}")


if __name__ == "__main__":
    main()
    
