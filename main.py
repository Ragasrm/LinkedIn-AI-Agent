"""
Purpose: 
        This file is the entry point for the LinkedIn AI Agent application.

Responsibilities:
        - Load environment variables from the .env file.
        - Initialize the Notion API client with the provided API key and page ID.
        - Retrieve and process data from the Normalized Notion content.
        - Identify and select the indivial topics
        - Prepare the selected topic for AI content generation



This module orchestrates the application workflow. 
Business logic is maintained in seperate modules

"""

# Standard library imports

import os
import sys
import json
import traceback

# Third party Library imports
from dotenv import load_dotenv
from notion_client import Client
from notion_client.errors import (
    APIResponseError, RequestTimeoutError
)

# Internal service import 
from services.notion_service import fetch_nested_blocks

# Internal Processor imports
from processors.topic_processor import (extract_topic, select_topic, prepare_ai_payload)


def main():
    """
    Execute the LinkedIn AI Agent workflow
    """

    # Step 1 : Load environment variables from .env file
    load_dotenv()

    # Retrieve Notion API key and page ID from environment variables
    api_token = os.getenv("NOTION_API_KEY")
    page_id = os.getenv("NOTION_PAGE_ID")

    # Step 2: Check if the API key and page ID are provided
    if not api_token or not page_id:
        raise ValueError("Notion API key and page ID must be set in the .env file.")

    
    # Step 3:  Initialize the Notion client
    notion = Client(auth=api_token)


    # Step 4: Retrieve Notion Content
    
    # Fetching nested blocks using page_id 
    blocks = fetch_nested_blocks(notion, page_id)


    # Step 5: Identify available topics
    topics = extract_topic(blocks)

    # Step 6: select an indivial topics
    selected_topic = select_topic(topics)

     # stop execution if no topic is selected
    if selected_topic is None:
        print("No topic selected. Existing..!")
        return

    #  Step 7: Prepare the selected topic for AI generation
    ai_payload = prepare_ai_payload(selected_topic)

    #  Step 8: Display Final AI-Ready JSON
    print("\nExtracted AI Content:")
    print(json.dumps(
        ai_payload, 
        indent=4, 
        ensure_ascii=False
    ))


# Application Entry Point

if __name__ == "__main__":

    try:
        main()

    # Handle Notion API Failur
    except APIResponseError as error:
        print(f"\n[ERROR] Notion API Failur: {error}",
        file=sys.stderr
        )
        sys.exit(1)

    # Handle Notion API request Timeouts
    except RequestTimeoutError:
        print(f"\n[ERROR] Notion API Request time out",
                file=sys.stderr
                )
        sys.exit(1)

    # Handle invalid configuration or values
    except ValueError as error:
        print(f"\n[ERROR] Invalid value: {error}",
                file=sys.stderr
                )
        sys.exit(1)

    # Handle Manual application cancellation
    except KeyboardInterrupt:
        print(f"\n[ERROR] Application cancelled by user",
                file=sys.stderr
                )
        sys.exit(1)

    # Handle unexpected application failurs
    except Exception:
        print(f"\n[ERROR] Unexpected Error occured",
                file=sys.stderr
                )
        sys.exit(1)

    
    
