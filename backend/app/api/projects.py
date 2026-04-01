from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models import Project, ScoringResult
from app.schemas.project import ProjectCreate, ProjectRead, ScoreRead
from app.services.scorer import classify_level, total_score

router = APIRouter(prefix="/projects", tags=["projects"])


@router.post("", response_model=ProjectRead)
def create_project(payload: ProjectCreate, db: Session = Depends(get_db)):
    if db.query(Project).filter(Project.source_url == str(payload.source_url)).first():
        raise HTTPException(status_code=409, detail="Project source_url already exists")

    item = Project(**payload.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


@router.get("", response_model=list[ProjectRead])
def list_projects(db: Session = Depends(get_db)):
    return db.query(Project).order_by(Project.id.desc()).all()


@router.post("/{project_id}/score", response_model=ScoreRead)
def score_project(project_id: int, db: Session = Depends(get_db)):
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    values = {
        "qualification_match": 22.0,
        "experience_match": 18.0,
        "price_competitiveness": 16.0,
        "response_speed": 20.0,
        "profit_quality": 15.0,
    }
    total = total_score(values)
    level = classify_level(total)

    scoring = project.scoring or ScoringResult(project_id=project.id)
    scoring.qualification_match = values["qualification_match"]
    scoring.experience_match = values["experience_match"]
    scoring.price_competitiveness = values["price_competitiveness"]
    scoring.response_speed = values["response_speed"]
    scoring.profit_quality = values["profit_quality"]
    scoring.total_score = total
    scoring.level = level
    scoring.explanation = "MVP默认评分，可替换为规则引擎/ML模型。"

    project.status = "qualified" if level != "drop" else "dropped"

    db.add(scoring)
    db.add(project)
    db.commit()
    db.refresh(scoring)
    return scoring
