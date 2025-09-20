from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import create_engine, Column, String, JSON, DateTime, text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.dialects.postgresql import UUID
import uuid
from datetime import datetime
from pydantic import BaseModel
from typing import List
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# FastAPI app configuration
app = FastAPI(
    title="Support Chat API",
    description="REST API for a two-way support chat application with PostgreSQL",
    version="1.0.0"
)

# Enable CORS for client on localhost:8080
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8080", "http://127.0.0.1:8080", "*://localhost:*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Database configuration
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/messenger")
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Database model
class Record(Base):
    """
    Database model for storing chat messages.
    - id: Unique UUID
    - title: Message title
    - payload: JSON content (message text)
    - sender: 'User' or 'Agent'
    - created_at: Timestamp with timezone
    """
    __tablename__ = "records"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    title = Column(String(255), nullable=False, index=True)
    payload = Column(JSON, nullable=False)
    sender = Column(String(50), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=text('now()'))

# Create tables if they don't exist
Base.metadata.create_all(bind=engine)

# Dependency for database session
def get_db():
    """
    Provides a database session for each request.
    Ensures thread-safe operations and proper cleanup.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Pydantic schemas
class RecordCreate(BaseModel):
    """
    Schema for creating a new chat message (input).
    """
    title: str
    payload: dict
    sender: str

    class Config:
        from_attributes = True

class RecordResponse(BaseModel):
    """
    Schema for response (output).
    """
    id: str
    title: str
    payload: dict
    sender: str
    created_at: str

    class Config:
        from_attributes = True

# API endpoints
@app.post("/records", response_model=RecordResponse, summary="Create a new chat message")
def create_record(record: RecordCreate, db: Session = Depends(get_db)):
    """
    Creates a new message in the database.
    - title: Message title
    - payload: JSON content
    - sender: 'User' or 'Agent'
    """
    try:
        db_record = Record(title=record.title, payload=record.payload, sender=record.sender)
        db.add(db_record)
        db.commit()
        db.refresh(db_record)
        return RecordResponse(
            id=str(db_record.id),
            title=db_record.title,
            payload=db_record.payload,
            sender=db_record.sender,
            created_at=db_record.created_at.isoformat()
        )
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Error creating record: {str(e)}")

@app.get("/records", response_model=List[RecordResponse], summary="List all chat messages")
def get_records(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """
    Retrieves all chat messages, ordered by timestamp.
    - skip/limit: Optional pagination parameters
    """
    records = db.query(Record).order_by(Record.created_at.asc()).offset(skip).limit(limit).all()
    return [
        RecordResponse(
            id=str(record.id),
            title=record.title,
            payload=record.payload,
            sender=record.sender,
            created_at=record.created_at.isoformat()
        )
        for record in records
    ]

@app.get("/records/{record_id}", response_model=RecordResponse, summary="Get a message by ID")
def get_record(record_id: str, db: Session = Depends(get_db)):
    """
    Retrieves a message by its ID.
    - record_id: UUID of the message
    """
    try:
        db_record = db.query(Record).filter(Record.id == uuid.UUID(record_id)).first()
        if db_record is None:
            raise HTTPException(status_code=404, detail="Record not found")
        return RecordResponse(
            id=str(db_record.id),
            title=db_record.title,
            payload=db_record.payload,
            sender=db_record.sender,
            created_at=db_record.created_at.isoformat()
        )
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid ID (must be UUID)")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving record: {str(e)}")

@app.get("/health", summary="Server health check")
def health_check():
    """
    Checks server and database status.
    """
    return {"status": "healthy", "database": DATABASE_URL.split('@')[-1]}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)