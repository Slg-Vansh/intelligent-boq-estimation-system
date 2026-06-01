"""
Gemini Normalizer Module

Handles AI-powered item description normalization using Google Gemini API.
Maps inconsistent item descriptions to standardized schema.
"""

import logging
from typing import List, Dict, Optional
import json

logger = logging.getLogger(__name__)


class GeminiNormalizer:
    """Uses Gemini API to normalize BOQ item descriptions."""
    
    def __init__(self, api_key: str, model: str = "gemini-2.0-flash"):
        """
        Initialize Gemini normalizer with API credentials.
        
        Args:
            api_key: Google Gemini API key
            model: Model name to use (default: gemini-2.0-flash)
        """
        self.api_key = api_key
        self.model = model
        self.client = None
    
    async def connect(self) -> bool:
        """
        Initialize connection to Gemini API.
        
        Returns:
            bool: True if connection successful, False otherwise
        """
        try:
            # Implementation will initialize genai client
            logger.info(f"Connected to Gemini API ({self.model})")
            return True
        except Exception as e:
            logger.error(f"Failed to connect to Gemini API: {e}")
            return False
    
    async def normalize_item(self, item: Dict) -> Dict:
        """
        Normalize a single BOQ item description using Gemini.
        
        Args:
            item: Item dictionary with description
            
        Returns:
            Normalized item with standardized fields
        """
        try:
            prompt = self._build_normalization_prompt(item)
            
            # Implementation will call Gemini API
            # response = await client.models.generate_content(
            #     model=self.model,
            #     contents=prompt
            # )
            
            normalized = {
                **item,
                "normalized_description": item.get("description", ""),
                "category": "general",
                "subcategory": "miscellaneous"
            }
            
            logger.info(f"Normalized item: {item.get('description', 'unknown')}")
            return normalized
        
        except Exception as e:
            logger.error(f"Error normalizing item: {e}")
            return item
    
    async def normalize_batch(self, items: List[Dict], batch_size: int = 15) -> List[Dict]:
        """
        Normalize multiple BOQ items in batches.
        
        Args:
            items: List of items to normalize
            batch_size: Number of items per API call
            
        Returns:
            List of normalized items
        """
        try:
            logger.info(f"Normalizing {len(items)} items in batches of {batch_size}")
            normalized_items = []
            
            for i in range(0, len(items), batch_size):
                batch = items[i:i + batch_size]
                
                # Implementation will process batch via Gemini
                for item in batch:
                    normalized = await self.normalize_item(item)
                    normalized_items.append(normalized)
            
            logger.info(f"Completed normalization of {len(normalized_items)} items")
            return normalized_items
        
        except Exception as e:
            logger.error(f"Error in batch normalization: {e}")
            return items
    
    def _build_normalization_prompt(self, item: Dict) -> str:
        """
        Build prompt for Gemini to normalize item description.
        
        Args:
            item: Item dictionary
            
        Returns:
            Formatted prompt string
        """
        description = item.get("description", "")
        quantity = item.get("quantity", "")
        unit = item.get("unit", "")
        
        prompt = f"""
        Normalize the following construction BOQ item:
        
        Description: {description}
        Quantity: {quantity}
        Unit: {unit}
        
        Return JSON with:
        - normalized_description: Standardized description
        - category: Item category (materials, labor, equipment, etc.)
        - subcategory: Specific subcategory
        - standardized_unit: Standard unit of measurement
        
        Return only valid JSON.
        """
        
        return prompt
    
    async def map_to_schema(self, items: List[Dict]) -> List[Dict]:
        """
        Map normalized items to standard BOQ schema.
        
        Args:
            items: List of normalized items
            
        Returns:
            Items mapped to standard schema
        """
        try:
            logger.info(f"Mapping {len(items)} items to standard schema")
            
            schema_items = []
            for item in items:
                mapped = {
                    "id": item.get("id", ""),
                    "description": item.get("normalized_description", item.get("description", "")),
                    "category": item.get("category", "general"),
                    "subcategory": item.get("subcategory", ""),
                    "quantity": float(item.get("quantity", 0)),
                    "unit": item.get("standardized_unit", item.get("unit", "")),
                    "rate": float(item.get("rate", 0)),
                    "amount": float(item.get("amount", 0))
                }
                schema_items.append(mapped)
            
            logger.info(f"Mapped {len(schema_items)} items to schema")
            return schema_items
        
        except Exception as e:
            logger.error(f"Error mapping to schema: {e}")
            return items
