from pydantic import BaseModel

class SmsRequest(BaseModel):
    clean_message: str

class SmsResponse(BaseModel):
    label: str
    risk_score: float
    clean_message: str
    recommendation: str
    source: str
    reasons: list[str]
