"""
Purpose:
    Manege image generation using Cloudflare Workers AI

Responsibilities:
    - Validate Image generation configuration
    - Send Image generation requests
    - Decode generated Image data
    - Return image bytes

This module is independent of Notion retrieval,
LinkedIn Contenet generation and publishling
"""

import base64;
import requests;

def generate_image(
        account_id:str,
        api_token:str,
        model:str,
        prompt:str,
) -> bytes:
    """
    Generate Image using Cloud workers AI

    Arge:
        account_id : Cloudflare account id.
        api_token: Cloudflare API authentication Token.
        model: Image generation modal identification
        prompt: Image generation instaructions

    Return:
        Generated image as binary data
    """

    # Step 1: Validation Configuration
    if not account_id or not api_token or not model:
        raise ValueError(
            "Missing image generation configurations"
            )
    if not prompt.strip():
        raise ValueError("Image generation prompt is required..!")

    if len(prompt) > 2048:
        raise ValueError("Image prompt exceed 2048 characters")


    # Prepare AI End points


# curl https://api.cloudflare.com/client/v4/accounts/$CLOUDFLARE_ACCOUNT_ID/ai/run/@cf/black-forest-labs/flux-1-schnell  \
#   -X POST  \
#   -H "Authorization: Bearer $CLOUDFLARE_API_TOKEN"  \
#   -d '{ "prompt": "cyberpunk cat", "seed": "Random positive integer" }'

    endpoint = (
        "https://api.cloudflare.com/client/v4/accounts/"
        f"{account_id}/ai/run/{model}"
    )

    # Step 3: Prapare authentication headers

    headers = {
        "Authorization" : f"Bearer {api_token}",
        "content-Type": "application/json"
    }

    # Step 4: Prepare request payload

    payload = {
        "prompt": prompt,
        "steps":4
    }

    # Step 5: Send Image generation Request
    
    response = requests.post(
        endpoint, 
        headers=headers,
        json=payload,
        timeout=120
    )

    # Step 6: Validate HTTP response
    response.raise_for_status()

    # step 7 : Parse API response
    data = response.json()

    if not data.get("success"):
        raise ValueError(f"Image generation failed: {data.get("errors")}")

    # step 8 : Extract Base64 image
    encoded_image = (data.get("result") or{}).get("image")

    if not encoded_image:
        raise ValueError("Cloudflare returned no image data..!")

    # step 9 : Decode image into binary data
    image_bytes = base64.b64decode(
        encoded_image, validate=True
    )

    return image_bytes


    
    
    pass