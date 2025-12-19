from sqlalchemy.orm import Session
from models import Idea
from schemas import IdeaCreate, IdeaUpdate
def create_idea(db: Session, idea: IdeaCreate):
    db_idea = Idea(**idea.dict())
    db.add(db_idea)
    db.commit()
    db.refresh(db_idea)
    return db_idea
def get_ideas(db: Session):
    return db.query(Idea).all()
def update_idea(db: Session, idea_id: int, idea: IdeaUpdate):
    db_idea = db.query(Idea).filter(Idea.id == idea_id).first()
    if not db_idea:
        return None
    for key, value in idea.dict(exclude_unset=True).items():
        setattr(db_idea, key, value)
    db.commit()
    db.refresh(db_idea)
    return db_idea
