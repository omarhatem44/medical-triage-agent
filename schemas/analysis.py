from pydantic import BaseModel


class AnalysisResponse(BaseModel):

    confidence: float

    needs_clarification: bool