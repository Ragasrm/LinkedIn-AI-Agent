"""
Purpose:
    Identify and organize topic from normalized Notion page content

Responsibilities:
    - Extract indivitual topics
    - Preserve topic identier and content
    - Prepare topic for manual
"""

def extract_topic(blocks: list[dict]) -> list[dict]:
    """
    Extract direct child page as indivial topics
    """
    topics =[];

    for block in blocks:
        if block.get("type") == "child_page":
            topic = {
                "id":block.get("id"),
                "title": block.get("content"),
                "blocks": block.get("children", [])
            }

        topics.append(topic)
    return topics;

def select_topic(topics:list[dict]) -> dict | None:
    """
    Purpose:
        Allow user to select the topic from the list

    Args:
        list of extracted toipic of dictionaries

    Return:
        Return the selected dictionary or None if cancelled
    """
    if not topics:
        print("No topics available..!")
        return None

    # display available topics
    print("\nAvailable Topics")
    print("-"*50)

    for index, topic in enumerate(topics,  start=1):
        print(f"{index}. {topic['title']}")
    print("0, to Exit")


    # Validate user selection
    while True:
        try:
            choice = int(input("\nSelect a topic:"))

            if choice ==0:
                return None

            if 1 <= choice <= len(topics):
                return topics[choice - 1]

            print("Invalid topic number. Try again..!")

        except ValueError:
            print("Print enter the valid number.!")

def extract_content(blocks:list[dict]) -> dict:

    """
    Purpose:
        Extract meaningfull text and source URLs from normalized Notion blocks
    
    Responsiblities:
        - Collect text content
        - Collect embedded hyperlinks
        - Process nested blocks recursively
        - Remove duplicate URLS

    Args:
        blocks: List of normalized notion blocks
    
    returns:
        Dictionary containing text and URLs
    """

    content_parts = []
    urls = []

    for block in blocks:

        #Extract current block content
        content = block.get("content", "")

        if content.strip():
            content_parts.append(content)

        # Collect source URL
        urls.extend(block.get("urls", []))

        # process nested blocks recurively
        children = block.get("children", [])

        if children:
            nested_content = extract_content(children)

            if nested_content["content"]:
                content_parts.append(
                    nested_content["content"]
                )
            urls.extend(nested_content["urls"])

    return {
        "content": "\n".join(content_parts),
        "urls": list(dict.fromkeys(urls))
    }

def prepare_ai_payload(topic:dict)-> dict:
    """
    Purpose:
            Prepare the selected topic into AI generated content payload
    
    Args:
            topic: selected notion topic as dictionary

    Return:
            Optimized AI ready topic payload

    """

    return {
        "title": topic.get("title"),
        "blocks": optimize_blocks(
            topic.get("blocks",[])
        )
    };

def optimize_blocks(blocks:list[dict]) -> list[dict]:
    """
    Purpose:
            Optimize normalized Notion blocks for AI consumption

    Responsibility:
            - Remove unneccessary notion specific properties
            - Preserver meaningfull content and metadata
            - preserver URLS and nested blocks hierarchy.

    Return:
            List of optimized blocks
    """

    optimized_blocks = []

    for block in blocks:

        # initilized with block type
        optimized_block = {
            "type": block.get("type")
        };

        # Preserve meaning full content
        content = block.get("content", "")

        if content.strip():
            optimized_block["content"] = content

        #Preserver URLs when available
        urls = block.get("urls", [])

        if urls:
            optimized_block["urls"] = urls

        #preserve type-specific metadata
        metadata = block.get("metadata", {})

        if metadata:
            optimized_block["metadata"] = metadata

        # Recursive optimized nested blocks
        children = block.get("children", [])

        if children:
            optimized_block["children"] = optimize_blocks(children)

        optimized_blocks.append(optimized_block)

    return optimized_blocks