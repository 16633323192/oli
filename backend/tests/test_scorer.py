from app.services.scorer import classify_level, total_score


def test_total_score_and_level():
    values = {
        "qualification_match": 22.0,
        "experience_match": 18.0,
        "price_competitiveness": 16.0,
        "response_speed": 20.0,
        "profit_quality": 15.0,
    }
    total = total_score(values)
    assert total == 18.7
    assert classify_level(total) == "optional"
