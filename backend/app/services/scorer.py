from dataclasses import dataclass


@dataclass
class ScoreWeights:
    qualification_match: float = 0.30
    experience_match: float = 0.25
    price_competitiveness: float = 0.20
    response_speed: float = 0.10
    profit_quality: float = 0.15


DEFAULT_WEIGHTS = ScoreWeights()


def classify_level(total_score: float) -> str:
    if total_score >= 20:
        return "focus"
    if total_score >= 15:
        return "optional"
    return "drop"


def total_score(values: dict[str, float], weights: ScoreWeights = DEFAULT_WEIGHTS) -> float:
    weighted = (
        values["qualification_match"] * weights.qualification_match
        + values["experience_match"] * weights.experience_match
        + values["price_competitiveness"] * weights.price_competitiveness
        + values["response_speed"] * weights.response_speed
        + values["profit_quality"] * weights.profit_quality
    )
    return round(weighted, 2)
