from pydantic import BaseModel, HttpUrl


class ProjectCreate(BaseModel):
    name: str
    source: str
    source_url: HttpUrl
    region: str
    industry: str
    budget: float | None = None


class ProjectRead(BaseModel):
    id: int
    name: str
    source: str
    source_url: HttpUrl
    region: str
    industry: str
    budget: float | None
    status: str

    class Config:
        from_attributes = True


class ScoreRead(BaseModel):
    qualification_match: float
    experience_match: float
    price_competitiveness: float
    response_speed: float
    profit_quality: float
    total_score: float
    level: str
    explanation: str

    class Config:
        from_attributes = True
