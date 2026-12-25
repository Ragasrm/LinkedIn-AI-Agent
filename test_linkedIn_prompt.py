"""
Purpose:
    Verify the LinkedIn Promot construction independenlty
    without consuming LLM API quota.
"""

from prompts.linkedin_propmt import build_linkedIn_prompt


def main():
    # Sample optimized Notion Payload
    ai_payload = {
        "title": "Agentic AI",
        "blocks": [
            {"type": "heading_1", "content": "Intriduction"},
            {
                "type": "paragraph",
                "content": "Ai agent can plan task and use external tool",
            },
        ],
    }


    # build linkedIn content generation promt
    prompt = build_linkedIn_prompt(ai_payload)

    print("-"*50)
    print(prompt)


if __name__ == "__main__":
    main()
