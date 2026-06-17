from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.scores import ScoreCreate, ScoreResponse
from app.auth import get_current_user
from app.crud.scores import (
    list_scores as crud_list_scores,
    create_score as crud_create_score,
    get_score as crud_get_score,
)

router = APIRouter(dependencies=[Depends(get_current_user)])


@router.get("/scores", response_model=list[ScoreResponse])
def list_scores(db: Session = Depends(get_db)):
    return crud_list_scores(db)


@router.get("/scores/{score_id}", response_model=ScoreResponse)
def get_score(score_id: int, db: Session = Depends(get_db)):
    return crud_get_score(db, score_id)


@router.post("/scores", response_model=ScoreResponse)
def create_score(score: ScoreCreate, db: Session = Depends(get_db)):
    return crud_create_score(db, score)
