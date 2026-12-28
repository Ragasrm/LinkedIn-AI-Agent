"""
Purpose:
    Independtly test cloudflare Workers AI
    connectivity and basic inage generation.
"""

import os
import traceback
from pathlib import Path

import requests
from dotenv import load_dotenv

from services.image_service import generate_image


def main():
    """
    Generate and save a sample technical illutration
    """

    # step 1: load env
    load_dotenv()

    account_id = os.getenv("CLOUDFLARE_ACCOUNT_ID")
    api_token = os.getenv("CLOUDFLARE_API_TOKEN")
    model = os.getenv("IMAGE_MODEL")

    # step 2: prepare sample image prompt

    promt = """
    create a professional square cartoon illustration showing two software engineer discussing Agentic AI.

    Person A is a curious developer asking a question. 

    person B is an experienced engineer explaining how AI agents plan tesk and use external tools.

    Include a white board with sample techinical workflow.

    use modern office environment, expressive characters,
    clean composition and professional colors.

    Include speach bubbles.

    Make the illutration suitable for an eduction linkedIN technology post.

    """


    # step 3: Generate Image
    print("Image model", model)
    print("Generating image....", flush=True)
    image_bytes =generate_image(
        account_id=account_id,
        api_token=api_token,
        model=model,
        prompt=promt
    )


    # step 4:  Prepare temporary output directory
    output_dir =Path("output/image")
    output_dir.mkdir(parents=True, exist_ok=True)

    # Step 5: Identify the basic imag format
    if image_bytes.startswith(b"\xff\xd8\xff"):
        extension = "jpg"
    elif image_bytes.startswith(b"\x89PNG\r\n\x1a\n"):
        extension = "png"

    else:
        raise ValueError("Unexpected image format..!")

    # Step 6: Save generated image
    image_path = output_dir / f"sample_image.{extension}"
    image_path.write_bytes(image_bytes)

    # Step 7 : Display result
    print("\nImage generated successfully...")
    print("Image Size:", len(image_bytes), "bytes")
    print("Image path", image_path.resolve())

if __name__ == "__main__":
    try:
        main()

    except requests.exceptions.HTTPError as error:
        print("\n[ERROR] Cloudflare API request failed")

        if error.response is not None:
            print("Status code:", error.response.status_code)
            print("Error Details:", error.response.text)

        raise SystemExit(1)
    
    except requests.exceptions.Timeout:
         print("\n[ERROR] Image generation request time out")
         raise SystemExit(1)

    except requests.exceptions.ConnectionError:
        print("\n[ERROR] connecttion failed")
        raise SystemExit(1)

    except Exception:
        traceback.print_exc()
        raise SystemExit(1)



