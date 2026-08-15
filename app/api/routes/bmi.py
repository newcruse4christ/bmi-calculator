from fastapi import APIRouter, HTTPException

from app.schemas.bmi import BMIRequest, BMIResponse
from app.services.bmi_service import calculate_bmi, classify_bmi

router = APIRouter(prefix="/api", tags=["BMI"])


@router.get("/health")
def health_check() -> dict:
    return {"status": "ok", "service": "bmi-calculator"}


@router.post("/bmi", response_model=BMIResponse)
def compute_bmi(payload: BMIRequest) -> BMIResponse:
    try:
        result = calculate_bmi(payload.weight_kg, payload.height_cm)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    return BMIResponse(
        bmi=round(result, 2),
        category=classify_bmi(result),
        weight_kg=payload.weight_kg,
        height_cm=payload.height_cm,
    )
