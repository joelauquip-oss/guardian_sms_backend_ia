from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.model_service import ModelService
from app.rule_explainer import get_reasons
from app.schemas import SmsRequest, SmsResponse
from app.tokenizer import tokenize_sms

app = FastAPI(
    title="Guardian SMS API",
    description="API de detección de SMS fraudulentos usando Machine Learning",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

model_service = ModelService()

@app.get("/")
def root():
    return {
        "status": "ok",
        "message": "Guardian SMS API funcionando correctamente",
    }

@app.post("/predict", response_model=SmsResponse)
def predict_sms(request: SmsRequest):
    clean_message = tokenize_sms(request.clean_message)
    label, risk_score = model_service.predict(clean_message)

    if label == "phishing":
        recommendation = (
            "Mensaje sospechoso. No abras enlaces, no ingreses claves "
            "y no compartas códigos."
        )
    else:
        recommendation = (
            "Mensaje aparentemente seguro. Mantén precaución si contiene "
            "enlaces o solicita datos personales."
        )

    reasons = get_reasons(
        clean_message=clean_message,
        label=label,
        risk_score=risk_score,
    )

    return SmsResponse(
        label=label,
        risk_score=risk_score,
        clean_message=clean_message,
        recommendation=recommendation,
        source="server_ml",
        reasons=reasons,
    )
