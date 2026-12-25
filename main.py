"""
Purpose: 
        This file is the entry point for the LinkedIn AI Agent application.

Responsibilities:
        - Load environment variables from the .env file.
        - Initialize the Notion API client with the provided API key and page ID.
        - Retrieve and process data from the Normalized Notion content.
        - Identify and select the indivial topics
        - Prepare the selected topic for AI content generation
        - Initialize Groq client
        - Generate linkedin Content
        - Display readable linkedin post
        - Manage centralized application-level exception handling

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
from services.ai_service import create_client,generate_linkedIn_post

# Internal Processor imports
from processors.topic_processor import (extract_topic, select_topic, prepare_ai_payload)

from groq import APIStatusError, APIConnectionError


def main():
    """
    Execute the LinkedIn AI Agent workflow
    """

    # Step 1 : Load environment variables from .env file
    load_dotenv()

    # Retrieve Notion API key and page ID from environment variables
    
    notion_api_token = os.getenv("NOTION_API_KEY")
    page_id = os.getenv("NOTION_PAGE_ID")

    # AI configuration
    ai_provider = os.getenv("AI_PROVIDER")
    ai_api_key = os.getenv("API_KEY")
    ai_model = os.getenv("MODEL")


    # Step 2: Check if the API key and page ID are provided
    if not notion_api_token or not page_id:
        raise ValueError("Notion API key and page ID must be set in the .env file.")

    # step 3: Validate AI configuration
    if not ai_api_key or not ai_model:
        raise ValueError("Missing AI configuration in the .env file.")

    if ai_provider != "groq":
        raise ValueError("Un supported AI provider..")

    
    # Step 4:  Initialize the Notion client
    notion = Client(auth=notion_api_token)


    # Step 5: Retrieve Notion Content
    print(" Retrieve Notion Content...!", flush=True)

    # Fetching nested blocks using page_id 
    blocks = fetch_nested_blocks(notion, page_id)


    # Step 6: Identify available topics
    topics = extract_topic(blocks)

    # Step 7: select an indivial topics
    selected_topic = select_topic(topics)

     # stop execution if no topic is selected
    if selected_topic is None:
        print("No topic selected. Existing..!")
        return

    #  Step 8: Prepare the selected topic for AI generation
    ai_payload = prepare_ai_payload(selected_topic)

    # step 9: Initialize Groq client
    ai_client = create_client(ai_api_key)

    # step 10: generate linkedin Content
    print("\nSelected Topic:", ai_payload["title"])
    print("Ai Provider", ai_provider)
    print("Ai model", ai_model)

    print(" Generating LinkedIn Post...!", flush=True)

    linkedIn_response = generate_linkedIn_post(
        ai_client, 
        ai_model,
        ai_payload
    )

    # Step 11: Disply complete validated JSON
    print("\nGenerated LinkedIN Response")
    print(json.dumps(
        linkedIn_response, 
        indent=4, 
        ensure_ascii=False
    ))

    # Step 12: Display readable linkedin post
    print("\n" + "=" * 50)
    print("LINKEDIN POST")
    print("="*50)

    print(linkedIn_response["post_content"])

    print("\n" + " ".join(
        linkedIn_response["hashtags"]
    ))

    print("=" * 50)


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

    # handle Groq API failures
    except APIStatusError as error:
        print(f"\n[ERROR] Groq API failure:: {error.status_code}",
                file=sys.stderr
                )
        print(error.message, file=sys.stderr)
        sys.exit(1)

    # Handle Groq connection failures:
    except APIConnectionError as error:
        print(f"\n[ERROR] Groq Connection failures: {error}",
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

    
    
