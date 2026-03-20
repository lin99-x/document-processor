from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Query
from sqlalchemy.orm import Session
from typing import List

from app.db.database import get_db
from app.models.document import Document
from app.schemas.document import DocumentResponse
from app.services.pdf_service import save_and_extract_text, delete_file
from app.services.ai_service import process_with_ai

router = APIRouter()


@router.post("/documents", response_model=DocumentResponse)
async def create_document(file: UploadFile = File(...), db: Session = Depends(get_db)):
    filename, extracted_text = await save_and_extract_text(file)

    ai_result = process_with_ai(extracted_text)

    document = Document(
        filename=file.filename,
        file_path=filename,
        extracted_text=extracted_text,
        summary=ai_result.get("summary"),
        keywords=ai_result.get("keywords"),
        analysis=ai_result.get("analysis")
    )
    db.add(document)
    db.commit()
    db.refresh(document)

    return document


@router.get("/documents", response_model=List[DocumentResponse])
def list_documents(db: Session = Depends(get_db)):
    return db.query(Document).order_by(Document.created_at.desc()).all()


@router.get("/documents/{document_id}", response_model=DocumentResponse)
def get_document(document_id: int, db: Session = Depends(get_db)):
    document = db.query(Document).filter(Document.id == document_id).first()
    if not document:
        raise HTTPException(status_code=404, detail="Document not found")
    return document


@router.delete("/documents/{document_id}")
def delete_document(document_id: int, db: Session = Depends(get_db)):
    document = db.query(Document).filter(Document.id == document_id).first()
    if not document:
        raise HTTPException(status_code=404, detail="Document not found")

    delete_file(document.file_path)
    db.delete(document)
    db.commit()

    return {"message": "Document deleted successfully"}


@router.get("/documents/search/", response_model=List[DocumentResponse])
def search_documents(q: str = Query(..., min_length=1), db: Session = Depends(get_db)):
    documents = db.query(Document).filter(
        Document.extracted_text.ilike(f"%{q}%")
    ).all()
    return documents