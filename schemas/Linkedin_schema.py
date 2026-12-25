"""
Purpose:
    Define expected JSON structure for AI-generated
    linkedin content

Responsibilites:
    - Define required response properties
    - Define expected data types
    - Support structured AI output generation.


This module does not make external API calls
"""

LINKEDIN_POST_SCHEMA = {
    "type": "object",
    "properties": {
        "title": {"type": "string"},
        "technical_analysis": {
            "type": "object",
            "properties": {
                "summary": {
                    "type": "string",
                },
                "key_insights": {
                    "type": "array",
                    "items": {"type": "string"},
                },
                "practical_use_cases": {
                    "type": "array",
                    "items": {"type": "string"},
                },
                "limitations": {
                    "type": "array",
                    "items": {"type": "string"},
                },
            },
            "required": [
                "summary",
                "key_insights",
                "practical_use_cases",
                "limitations",
            ],
            "additionalProperties": False,
        },
        "post_content": {"type": "string"},
        "hashtags": {
            "type": "array",
            "items": {"type": "string"},
        },
        "source_urls": {
            "type": "array",
            "items": {"type": "string"},
        },
        "research_limitations": {
            "type": "array",
            "items": {"type": "string"},
        },
    },
    "required": [
        "title",
        "technical_analysis",
        "post_content",
        "hashtags",
        "source_urls",
        "research_limitations",
    ],
    "additionalProperties": False,
}
