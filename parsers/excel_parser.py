"""
Excel Parser Module

Normalizes and extracts data from Excel BOQ files using openpyxl and pandas.
"""

import logging
from typing import List, Dict, Optional
from pathlib import Path

logger = logging.getLogger(__name__)


class ExcelParser:
    """Parses Excel BOQ files and normalizes format."""
    
    def __init__(self, excel_path: str):
        """
        Initialize Excel parser with file path.
        
        Args:
            excel_path: Path to Excel file (.xlsx or .xls)
        """
        self.excel_path = excel_path
        self.sheets = {}
        self.active_sheet = None
    
    async def read_sheets(self) -> Dict[str, List[Dict]]:
        """
        Read all sheets from Excel file.
        
        Returns:
            Dictionary mapping sheet names to row data
        """
        try:
            logger.info(f"Reading sheets from {self.excel_path}")
            sheets = {}
            
            # Implementation will use openpyxl or pandas
            # df = pd.read_excel(self.excel_path, sheet_name=None)
            
            self.sheets = sheets
            logger.info(f"Read {len(sheets)} sheets")
            return sheets
        
        except Exception as e:
            logger.error(f"Error reading Excel sheets: {e}")
            return {}
    
    async def detect_boq_sheet(self) -> Optional[str]:
        """
        Auto-detect which sheet contains BOQ data.
        Looks for common sheet name patterns.
        
        Returns:
            Sheet name containing BOQ data, or None if not found
        """
        try:
            common_patterns = ['boq', 'quotation', 'bill', 'schedule', 'items']
            
            for sheet_name in self.sheets.keys():
                if any(pattern in sheet_name.lower() for pattern in common_patterns):
                    self.active_sheet = sheet_name
                    logger.info(f"Detected BOQ sheet: {sheet_name}")
                    return sheet_name
            
            # Default to first sheet if no match
            if self.sheets:
                self.active_sheet = list(self.sheets.keys())[0]
                logger.info(f"Using first sheet as BOQ: {self.active_sheet}")
                return self.active_sheet
            
            return None
        
        except Exception as e:
            logger.error(f"Error detecting BOQ sheet: {e}")
            return None
    
    async def normalize_headers(self, sheet_name: str) -> List[str]:
        """
        Normalize column headers to standard format.
        
        Args:
            sheet_name: Name of sheet to process
            
        Returns:
            List of normalized header names
        """
        try:
            logger.info(f"Normalizing headers in {sheet_name}")
            
            # Map common header variations to standard names
            header_mapping = {
                'item': ['item', 'item no', 'item#', 'description'],
                'quantity': ['qty', 'quantity', 'qnty', 'qty.'],
                'unit': ['unit', 'uom', 'unit of measure'],
                'rate': ['rate', 'unit rate', 'price', 'unit price'],
                'amount': ['amount', 'total', 'value', 'cost']
            }
            
            normalized = []
            # Implementation will normalize actual headers
            
            return normalized
        
        except Exception as e:
            logger.error(f"Error normalizing headers: {e}")
            return []
    
    async def parse_boq(self) -> Dict:
        """
        Parse complete BOQ from Excel file.
        
        Returns:
            Structured BOQ data as dictionary
        """
        try:
            logger.info(f"Parsing BOQ from {self.excel_path}")
            
            await self.read_sheets()
            sheet_name = await self.detect_boq_sheet()
            
            if not sheet_name:
                logger.error("Could not detect BOQ sheet")
                return {}
            
            await self.normalize_headers(sheet_name)
            
            boq_data = {
                "file": Path(self.excel_path).name,
                "format": "excel",
                "sheet": sheet_name,
                "items": self.sheets.get(sheet_name, [])
            }
            
            logger.info(f"Parsed {len(boq_data['items'])} items from BOQ")
            return boq_data
        
        except Exception as e:
            logger.error(f"Error parsing BOQ: {e}")
            return {}
    
    @staticmethod
    def validate_excel(excel_path: str) -> bool:
        """
        Validate that Excel file exists and is readable.
        
        Args:
            excel_path: Path to Excel file
            
        Returns:
            bool: True if valid Excel file, False otherwise
        """
        try:
            path = Path(excel_path)
            valid_extensions = {'.xlsx', '.xls', '.csv'}
            if not path.exists() or path.suffix.lower() not in valid_extensions:
                return False
            # Implementation will do actual Excel validation
            return True
        except Exception as e:
            logger.error(f"Excel validation error: {e}")
            return False
