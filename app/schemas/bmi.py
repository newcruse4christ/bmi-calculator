from pydantic import BaseModel, Field, ConfigDict


class BMIRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    weight_kg: float = Field(..., gt=0, description="Weight in kilograms")
    height_cm: float = Field(..., gt=0, description="Height in centimeters")


class BMIResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")

    bmi: float
    category: str
    weight_kg: float
    height_cm: float
