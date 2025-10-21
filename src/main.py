from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List
from . import models, schemas, database

app = FastAPI(
    title="Glossary API",
    description="A REST API for managing glossary terms",
    version="1.0.0"
)

models.Base.metadata.create_all(bind=database.engine)


def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
async def root():
    return {"message": "Glossary API is running"}


@app.get("/terms/", response_model=List[schemas.Term])
def get_all_terms(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    terms = db.query(models.Term).offset(skip).limit(limit).all()
    return terms


@app.get("/terms/{term_name}", response_model=schemas.Term)
def get_term(term_name: str, db: Session = Depends(get_db)):
    term = db.query(models.Term).filter(models.Term.name == term_name).first()
    if term is None:
        raise HTTPException(status_code=404, detail="Term not found")
    return term


@app.post("/terms/", response_model=schemas.Term)
def create_term(term: schemas.TermCreate, db: Session = Depends(get_db)):
    db_term = db.query(models.Term).filter(models.Term.name == term.name).first()
    if db_term:
        raise HTTPException(status_code=400, detail="Term already exists")

    db_term = models.Term(name=term.name, description=term.description)
    db.add(db_term)
    db.commit()
    db.refresh(db_term)
    return db_term


@app.put("/terms/{term_name}", response_model=schemas.Term)
def update_term(term_name: str, term: schemas.TermUpdate, db: Session = Depends(get_db)):
    db_term = db.query(models.Term).filter(models.Term.name == term_name).first()
    if db_term is None:
        raise HTTPException(status_code=404, detail="Term not found")

    if term.description is not None:
        db_term.description = term.description

    db.commit()
    db.refresh(db_term)
    return db_term


@app.delete("/terms/{term_name}")
def delete_term(term_name: str, db: Session = Depends(get_db)):
    db_term = db.query(models.Term).filter(models.Term.name == term_name).first()
    if db_term is None:
        raise HTTPException(status_code=404, detail="Term not found")

    db.delete(db_term)
    db.commit()
    return {"message": "Term deleted successfully"}