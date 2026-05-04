from pathlib import Path
import joblib

MODEL_PATH = Path("models/phishing_model.joblib")

class ModelService:
    def __init__(self):
        if not MODEL_PATH.exists():
            raise FileNotFoundError(
                f"No se encontró el modelo en {MODEL_PATH}. Ejecuta primero: python train_model.py"
            )
        self.model = joblib.load(MODEL_PATH)

    def predict(self, text: str) -> tuple[str, float]:
        label = self.model.predict([text])[0]
        risk_score = 0.0

        classifier = self.model.named_steps.get("classifier")

        if hasattr(classifier, "predict_proba"):
            probabilities = self.model.predict_proba([text])[0]
            classes = list(classifier.classes_)

            if "phishing" in classes:
                phishing_index = classes.index("phishing")
                risk_score = float(probabilities[phishing_index])

        return str(label), risk_score
