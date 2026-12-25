
import os
import json
import traceback

from dotenv import load_dotenv
from groq import APIStatusError, APIConnectionError

from services.ai_service import (
    create_client, 
    generate_text,
    generate_linkedIn_post
)


def main():
    """
    verify Groq conneitivity

    """
    
    
    load_dotenv()

    api_key = os.getenv("API_KEY")
    model = os.getenv("MODEL")

    client = create_client(api_key=api_key)

    prompt = "Explain AGentic AI in three simple sentence"

    response = generate_text(
        client, 
        model, 
        prompt
    )
    
    print("\n GENERATED CONTENT")
    print(response)

def test_linkedIn_generation():
    
    """
    verify linkedIn content generation using a sample optimized Notion payload.

    """


    load_dotenv()

    api_key = os.getenv("API_KEY")
    model = os.getenv("MODEL")


    client = create_client(api_key=api_key)

    # Sample optimized Notion payload
    ai_payload = {
        "title": "Agentic AI",
        "blocks": [
            {"type": "heading_1", "content": "Intriduction"},
            {
                "type": "paragraph",
                "content": (
                    "Ai agent can plan task"
                    "use external tools and execute"
                    "multi-step workflow"
                    )
            },
            {"type": "heading_2", "content": "Pratical example"},
                        {
                            "type": "paragraph",
                            "content": (
                                "Ai agent can retrieve research"
                                "from notion and generate linkedin"
                                "contenet for human approval"
                                )
                        },
        ],
    }

    print("AI MODEL:", model)
    print("GENERATING LinkedIN POST...!", flush=True)

    response = generate_linkedIn_post(
        client, 
        model,
        ai_payload
    )


    print("\n GENERATED CONTENT")
    print(json.dumps(response,indent=4, ensure_ascii=False))
    print("\n Response type:",type(response).__name__)


if __name__ == "__main__":
    try:
        # Basic connectivity test
        # main()

        # linkedin content generation test
        test_linkedIn_generation()

    except APIStatusError as error:
        print("\n [ERROR] Groq API request failed")
        print("Status code:", error.status_code)
        print("Error Message", error.message)
        raise SystemExit(1)

    except APIConnectionError as error:
        print("\n [ERROR] Groq Connection failed")
        print("Error Message", str(error))
        raise SystemExit(1)

    except Exception:
        traceback.print_exc()
        raise SystemExit(1)