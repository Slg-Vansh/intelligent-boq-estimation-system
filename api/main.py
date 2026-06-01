"""
FastAPI Main Application

Central API endpoints for BOQ processing system.
"""

import logging
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import List, Optional
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="Intelligent BOQ Pricing & Estimation System",
    description="Automates BOQ processing from email to final commercial report",
    version="1.0.0"
)


# ─── Pydantic Models ───────────────────────────────────────────────

class BOQItem(BaseModel):
    """BOQ line item model."""
    id: str
    description: str
    quantity: float
    unit: str
    rate: float
    amount: float
    category: Optional[str] = None
    price_source: Optional[str] = None


class BOQRequest(BaseModel):
    """Request model for BOQ processing."""
    items: List[BOQItem]
    company_name: Optional[str] = None
    currency: Optional[str] = "INR"


class BOQResponse(BaseModel):
    """Response model for BOQ processing."""
    status: str
    message: str
    items_processed: int
    output_file: Optional[str] = None
    total_amount: float


# ─── Health Check ────────────────────────────────────────────────

@app.get("/health", tags=["Health"])
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "service": "BOQ Processor Pro",
        "version": "1.0.0"
    }


# ─── Upload & Process ────────────────────────────────────────────

@app.post("/api/v1/process-boq", response_model=BOQResponse, tags=["Processing"])
async def process_boq(boq_data: BOQRequest):
    """
    Process BOQ data with AI normalization and pricing.
    
    Args:
        boq_data: BOQ request with items
        
    Returns:
        BOQResponse with processing results
    """
    try:
        logger.info(f"Processing BOQ with {len(boq_data.items)} items")
        
        # Implementation will:
        # 1. Normalize item descriptions via Gemini
        # 2. Look up historical prices
        # 3. Fetch market prices if needed
        # 4. Apply business rules
        # 5. Generate Excel report
        # 6. Return file path
        
        total_amount = sum(item.amount for item in boq_data.items)
        
        response = BOQResponse(
            status="success",
            message=f"Processed {len(boq_data.items)} items",
            items_processed=len(boq_data.items),
            output_file=None,  # Will be set in implementation
            total_amount=total_amount
        )
        
        logger.info(f"BOQ processing completed: {response.message}")
        return response
    
    except Exception as e:
        logger.error(f"Error processing BOQ: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/v1/upload-file", tags=["Processing"])
async def upload_file(file: UploadFile = File(...)):
    """
    Upload and process BOQ file (PDF/Excel).
    
    Args:
        file: PDF or Excel BOQ file
        
    Returns:
        Processed BOQ data and file path
    """
    try:
        logger.info(f"Uploading file: {file.filename}")
        
        if file.content_type not in ["application/pdf", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"]:
            raise HTTPException(status_code=400, detail="Only PDF and Excel files are supported")
        
        # Implementation will:
        # 1. Save uploaded file
        # 2. Parse PDF or Excel
        # 3. Extract BOQ data
        # 4. Process through pipeline
        # 5. Return results
        
        return {
            "status": "success",
            "message": f"Uploaded file: {file.filename}",
            "file_name": file.filename
        }
    
    except Exception as e:
        logger.error(f"Error uploading file: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# ─── Email Processing ─────────────────────────────────────────────

@app.post("/api/v1/process-email", tags=["Email"])
async def process_email():
    """
    Trigger email inbox processing.
    Fetches new BOQ attachments and processes them.
    
    Returns:
        Processing status and count
    """
    try:
        logger.info("Starting email processing")
        
        # Implementation will:
        # 1. Connect to IMAP
        # 2. Fetch new emails with BOQ attachments
        # 3. Route to parsers
        # 4. Process through pipeline
        # 5. Send results back via SMTP
        # 6. Archive copies
        
        return {
            "status": "success",
            "message": "Email processing initiated",
            "emails_processed": 0,
            "boqs_generated": 0
        }
    
    except Exception as e:
        logger.error(f"Error in email processing: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# ─── Configuration ────────────────────────────────────────────────

@app.get("/api/v1/config", tags=["Configuration"])
async def get_config():
    """Get current system configuration (sanitized)."""
    return {
        "company_name": os.getenv("COMPANY_NAME"),
        "currency": os.getenv("DEFAULT_CURRENCY"),
        "markup_percentage": float(os.getenv("MARKUP_PERCENTAGE", 15)),
        "overhead_percentage": float(os.getenv("OVERHEAD_PERCENTAGE", 5)),
        "profit_percentage": float(os.getenv("PROFIT_PERCENTAGE", 10)),
        "contingency_percentage": float(os.getenv("CONTINGENCY_PERCENTAGE", 2)),
        "check_interval_minutes": int(os.getenv("CHECK_INTERVAL_MINUTES", 60))
    }


# ─── Server Info ──────────────────────────────────────────────────

@app.get("/api/v1/info", tags=["Info"])
async def server_info():
    """Get server and system information."""
    return {
        "service": "Intelligent BOQ Pricing & Estimation System",
        "version": "1.0.0",
        "status": "running",
        "debug": os.getenv("DEBUG", "false").lower() == "true"
    }


# ─── Error Handlers ───────────────────────────────────────────────

@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    """Global exception handler."""
    logger.error(f"Unhandled exception: {exc}")
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"}
    )


# ─── Startup & Shutdown ───────────────────────────────────────────

@app.on_event("startup")
async def startup_event():
    """Initialize connections and services on startup."""
    logger.info("BOQ Processing System starting up...")
    # Implementation will initialize:
    # - Database connections
    # - Email connections
    # - Gemini API client
    # - Background scheduler
    logger.info("System startup completed")


@app.on_event("shutdown")
async def shutdown_event():
    """Cleanup connections on shutdown."""
    logger.info("BOQ Processing System shutting down...")
    # Implementation will close:
    # - Database connections
    # - Email connections
    # - Background scheduler
    logger.info("System shutdown completed")


if __name__ == "__main__":
    import uvicorn
    
    port = int(os.getenv("APP_PORT", 8765))
    debug = os.getenv("DEBUG", "false").lower() == "true"
    
    uvicorn.run(
        "api.main:app",
        host="0.0.0.0",
        port=port,
        reload=debug,
        log_level="info"
    )
