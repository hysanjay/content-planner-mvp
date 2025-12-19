from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

import models, crud, schemas
from database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)
app = FastAPI(title="Content Planner API")
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/ideas", response_model=schemas.IdeaResponse)
def create_idea(idea: schemas.IdeaCreate, db: Session = Depends(get_db)):
    return crud.create_idea(db, idea)

@app.get("/ideas", response_model=list[schemas.IdeaResponse])
def list_ideas(db: Session = Depends(get_db)):
    return crud.get_ideas(db)

@app.put("/ideas/{idea_id}", response_model=schemas.IdeaResponse)
def update_idea(idea_id: int, idea: schemas.IdeaUpdate, db: Session = Depends(get_db)):
    updated_idea = crud.update_idea(db, idea_id, idea)
    if not updated_idea:
        raise HTTPException(status_code=404, detail="Idea not found")
    return updated_idea
