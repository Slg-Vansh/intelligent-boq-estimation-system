"""
Email Dispatcher Module

Handles SMTP delivery of completed BOQ reports and archival storage.
"""

import logging
from typing import List, Optional
from pathlib import Path
from datetime import datetime

logger = logging.getLogger(__name__)


class EmailDispatcher:
    """Delivers completed BOQ reports via email and archives copies."""
    
    def __init__(self, 
                 smtp_host: str, 
                 smtp_port: int, 
                 sender_email: str, 
                 sender_password: str):
        """
        Initialize email dispatcher with SMTP credentials.
        
        Args:
            smtp_host: SMTP server hostname
            smtp_port: SMTP server port
            sender_email: Sender email address
            sender_password: Sender email password or app-specific password
        """
        self.smtp_host = smtp_host
        self.smtp_port = smtp_port
        self.sender_email = sender_email
        self.sender_password = sender_password
        self.connection = None
    
    async def connect(self) -> bool:
        """
        Establish connection to SMTP server.
        
        Returns:
            bool: True if connection successful, False otherwise
        """
        try:
            logger.info(f"Connecting to SMTP server {self.smtp_host}:{self.smtp_port}")
            
            # Implementation will use SMTP/aiosmtplib
            
            return True
        
        except Exception as e:
            logger.error(f"Failed to connect to SMTP: {e}")
            return False
    
    async def send_boq(self, 
                      recipient_email: str, 
                      boq_file_path: str, 
                      subject: str = "Your BOQ Report - Processed",
                      body: str = None) -> bool:
        """
        Send completed BOQ file via email.
        
        Args:
            recipient_email: Recipient email address
            boq_file_path: Path to BOQ Excel file
            subject: Email subject line
            body: Email body text
            
        Returns:
            bool: True if sent successfully, False otherwise
        """
        try:
            logger.info(f"Sending BOQ to {recipient_email}")
            
            if not Path(boq_file_path).exists():
                logger.error(f"BOQ file not found: {boq_file_path}")
                return False
            
            if not body:
                body = self._get_default_body()
            
            # Implementation will:
            # - Create MIME message with attachment
            # - Send via SMTP connection
            
            logger.info(f"BOQ sent successfully to {recipient_email}")
            return True
        
        except Exception as e:
            logger.error(f"Error sending BOQ email: {e}")
            return False
    
    async def archive_boq(self, 
                         boq_file_path: str, 
                         archive_dir: str = "archives") -> Optional[str]:
        """
        Create archival copy of completed BOQ.
        
        Args:
            boq_file_path: Path to BOQ file to archive
            archive_dir: Directory to store archives
            
        Returns:
            Path to archived file or None if failed
        """
        try:
            logger.info(f"Archiving BOQ from {boq_file_path}")
            
            archive_path = Path(archive_dir)
            archive_path.mkdir(parents=True, exist_ok=True)
            
            # Create timestamped filename
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            original_name = Path(boq_file_path).stem
            archived_file = archive_path / f"{original_name}_{timestamp}.xlsx"
            
            # Implementation will copy file
            # shutil.copy(boq_file_path, archived_file)
            
            logger.info(f"BOQ archived to {archived_file}")
            return str(archived_file)
        
        except Exception as e:
            logger.error(f"Error archiving BOQ: {e}")
            return None
    
    async def send_with_archive(self, 
                               recipient_email: str, 
                               boq_file_path: str, 
                               archive_dir: str = "archives") -> bool:
        """
        Send BOQ email and create archival copy in one operation.
        
        Args:
            recipient_email: Recipient email address
            boq_file_path: Path to BOQ file
            archive_dir: Directory for archived copies
            
        Returns:
            bool: True if both send and archive successful
        """
        try:
            logger.info(f"Starting send with archive for {recipient_email}")
            
            # Send email
            send_success = await self.send_boq(recipient_email, boq_file_path)
            
            # Archive copy
            archive_path = await self.archive_boq(boq_file_path, archive_dir)
            
            success = send_success and archive_path is not None
            
            if success:
                logger.info(f"Completed send and archive: {archive_path}")
            else:
                logger.error("Send and archive operation partially failed")
            
            return success
        
        except Exception as e:
            logger.error(f"Error in send with archive: {e}")
            return False
    
    def _get_default_body(self) -> str:
        """Get default email body template."""
        return """
Dear Client,

Please find attached your processed Bill of Quantities (BOQ) report.

The BOQ has been:
- Normalized using AI processing
- Priced against our historical database and current market rates
- Processed with business margins and overhead

Should you have any questions or need modifications, please don't hesitate to contact us.

Best regards,
BOQ Processor Pro
"""
    
    async def disconnect(self):
        """Safely close SMTP connection."""
        try:
            if self.connection:
                self.connection.quit()
                logger.info("Disconnected from SMTP server")
        except Exception as e:
            logger.error(f"Error during disconnect: {e}")
