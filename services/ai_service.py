"""Manage client setup and text generation for the Gemini API."""

import traceback

from groq import Groq, APIStatusError

from prompts.linkedin_propmt import build_linkedIn_prompt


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


def generate_text(client: Groq, model: str, prompt: str) -> str:
    """Send a prompt to a Gemini model and return its generated text.

    Args:
        client: Configured Gemini API client.
        model: Gemini model identifier.
        prompt: Text to send to the model.

    Returns:
        The text from the model response.

    Raises:
        ValueError: If the model, prompt, or response text is missing or blank.
    """
    if not model or not model.strip():
        raise ValueError("A Gemini model is required.")
    if not prompt or not prompt.strip():
        raise ValueError("A prompt is required.")

    print("\n [DEBUG] Model:", model, flush=True)
    print("[DEBUG] Promt:", prompt, flush=True)
    print("[DEBUG] sending request to GEMINI", flush=True)

    try:
        # response = client.models.generate_content(model=model, contents=prompt)
        # text = getattr(response, "text", None)
        response = client.chat.completions.create(
            model=model,
            messages=[
                {
                    "role":"user",
                    "content": prompt
                }
            ]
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


    

    if not response.choices:
        raise ValueError("The response contains no text.")

    generated_text = response.choices[0].message.content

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

    # Generate linkedIn content using existing AI service
    generated_response = generate_text(
        client, 
        model, 
        prompt
    )

    return generated_response