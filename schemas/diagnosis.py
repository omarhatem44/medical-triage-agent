from pydantic import BaseModel


class DiagnosisResponse(BaseModel):

    conditions: list[str]

    recommendations: list[str]