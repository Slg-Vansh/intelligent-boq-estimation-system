"""
Attachment Router Module

Routes downloaded attachments to appropriate parsers based on file type.
"""

import logging
from pathlib import Path
from typing import Tuple, Optional

logger = logging.getLogger(__name__)


class AttachmentRouter:
    """Routes PDF and Excel attachments to correct parser."""
    
    SUPPORTED_EXTENSIONS = {
        '.pdf': 'pdf',
        '.xlsx': 'excel',
        '.xls': 'excel',
        '.csv': 'excel'
    }
    
    @staticmethod
    def get_file_type(file_path: str) -> Optional[str]:
        """
        Determine file type from extension.
        
        Args:
            file_path: Path to attachment file
            
        Returns:
            Type identifier ('pdf', 'excel') or None if unsupported
        """
        try:
            ext = Path(file_path).suffix.lower()
            file_type = AttachmentRouter.SUPPORTED_EXTENSIONS.get(ext)
            
            if file_type:
                logger.info(f"Identified {file_path} as {file_type}")
            else:
                logger.warning(f"Unsupported file type: {ext}")
            
            return file_type
        except Exception as e:
            logger.error(f"Error determining file type: {e}")
            return None
    
    @staticmethod
    async def route_attachment(file_path: str) -> Tuple[Optional[str], Optional[dict]]:
        """
        Route attachment to appropriate parser.
        
        Args:
            file_path: Path to attachment file
            
        Returns:
            Tuple of (file_type, parsed_data) or (None, None) if parsing fails
        """
        try:
            file_type = AttachmentRouter.get_file_type(file_path)
            
            if file_type == 'pdf':
                # Will import and call PDF parser
                logger.info(f"Routing {file_path} to PDF parser")
                return file_type, None
            
            elif file_type == 'excel':
                # Will import and call Excel parser
                logger.info(f"Routing {file_path} to Excel parser")
                return file_type, None
            
            else:
                logger.error(f"Cannot route unsupported file: {file_path}")
                return None, None
        
        except Exception as e:
            logger.error(f"Error routing attachment {file_path}: {e}")
            return None, None
    
    @staticmethod
    def validate_attachment(file_path: str) -> bool:
        """
        Validate that attachment exists and is readable.
        
        Args:
            file_path: Path to attachment file
            
        Returns:
            bool: True if valid, False otherwise
        """
        try:
            path = Path(file_path)
            return path.exists() and path.is_file() and path.stat().st_size > 0
        except Exception as e:
            logger.error(f"Validation error for {file_path}: {e}")
            return False
