from pydantic import BaseModel


class Settings(BaseModel):
    app_name: str = "BMI Calculator API"
    app_version: str = "1.0.0"
    debug: bool = False


settings = Settings()
