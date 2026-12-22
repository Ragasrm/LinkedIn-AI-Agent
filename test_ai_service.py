
import os

from dotenv import load_dotenv

from services.ai_service import (
    create_client, 
    generate_text
)

load_dotenv()

api_key = os.getenv("API_KEY")
modal = os.getenv("MODEL")


client = create_client(api_key=api_key)

promt = "give small explanation on linear regression"

text = generate_text(client, modal, promt)


print("\n GENERATED CONTENT")
print(text)