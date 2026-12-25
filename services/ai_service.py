"""Manage client setup and text generation for the Gemini API."""

import json
import traceback

from groq import Groq, APIStatusError

from prompts.linkedin_propmt import build_linkedIn_prompt

from schemas.Linkedin_schema import LINKEDIN_POST_SCHEMA


def create_client(api_key: str):
    """Create a client for the Gemini API.

    Args:
        api_key: Gemini API key used to authenticate requests.

    Returns:
        A Gemini client configured with the supplied API key.
    """
    if not api_key:
        raise ValueError("Missing Groq API key")
    #return genai.Client(api_key=api_key)
    return Groq(
        api_key=api_key,
        timeout=60.0,
        max_retries=0
    )


def generate_text(client: Groq, model: str, prompt: str, response_format:dict | None = None) -> str:
    """Send a prompt to a Gemini model and return its generated text.

    Args:
        client: Configured Gemini API client.
        model: Gemini model identifier.
        prompt: Text to send to the model.
        response_format: Optional response format configuration

    Returns:
        The text from the model response.

    Raises:
        ValueError: If the model, prompt, or response text is missing or blank.
    """

    if not model or not prompt.strip():
        raise ValueError("Model and Prompt are required.")

    # Prepare API request paremeter
    request_params = {
        "model": model,
        "messages": [
             {
                "role":"user",
                "content": prompt
            }
        ]
    }


    # include structured output configuration when required

    if response_format is not None:
        request_params["response_format"] = response_format
        


    try:
       # sending request to Groq
        response = client.chat.completions.create(
            **request_params
        )

    except APIStatusError as error:
        print("[DEBUG] API Request Failed", flush=True)
        print("Error Type:", type(error).__name__)
        print("status Code:", error.code)
        print("Error Message:", error.message)
        print("[DEBUG] Completed Error:", str(error))

        raise

    except Exception as error:

        print("[DEBUG] Unexpected failur")
        print("Error Type:", type(error).__name__)
        print("status Code:", error.code)
        print("Error Message:", error.message)
        print("[DEBUG] Completed Error:", str(error))

        traceback.print_exc()

        raise
    # validate response choices
    if not response.choices:
        raise ValueError("The response contains no text.")

    print("-"*50)
    print(json.dumps(response.to_json(indent=4)))
    choice = response.choices[0]


    if choice.finish_reason != "stop":
        raise ValueError(f"Incomplete AI response {choice.finish_reason}")



    # extract content
    generated_text = choice.message.content

    if not generated_text:
        return ValueError("No content")

    return generated_text

def generate_linkedIn_post(
        client: Groq,
        model: str,
        ai_payload: dict
) -> str:
    """
    Purposse: 
        Generate linkedIn content from optimized Notion research data.
    
    Responsibilites:
        - Build LinkedIn-specific instruction
        - Send the promot to AI model
        - Return the generated response

    Args:
        Clinet: Initialized Groq  API client
        model: AI model identier
        ai_payload: Optimized Notion topic dictionary
    
    Returns:
        Raw Ai-generated response as a string
    """

    # Build LinkedIn-specific prompt
    prompt = build_linkedIn_prompt(ai_payload)


    # Configure strict Json output
    response_format = {
        "type": "json_schema",
        "json_schema":{
            "name": "Linkedin_post",
            "strict": True,
            "schema": LINKEDIN_POST_SCHEMA
        }

    }

    # Generate linkedIn content using existing AI service
    generated_response = generate_text(
        client, 
        model, 
        prompt,
        response_format
    )

    return generated_response