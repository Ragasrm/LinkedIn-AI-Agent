"""
Purpose: 
        Parse and normalize raw notion block data.

Responsibilities:
        - Identify Notion block types.
        - Extract relevant information from Notion block objects.
        - Convert Notion block data into a more usable format.
"""

def parse_block(block: dict) -> dict:
     """
        Parse a Notion block object and return a normalized representation.
    
        Args:
            block (dict): The raw Notion block object.

        Returns:
            dict: A normalized representation of the Notion block.
            {
                "id": str,
                "type": str,
                "has_children": bool,
            }
     """
     return {
         "id": block.get("id"),
         "type": block.get("type"),
         "has_children": block.get("has_children", False)
     }



   
