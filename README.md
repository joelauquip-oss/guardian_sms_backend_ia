# Guardian SMS Backend IA

Servidor FastAPI + Scikit-learn para clasificar SMS como `phishing` o `safe`.

## Instalación

```bash
cd guardian_sms_backend_ia
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python train_model.py
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Probar

Abre:

```text
http://127.0.0.1:8000/docs
```

PowerShell:

```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8000/predict" -Method Post -ContentType "application/json" -Body '{"clean_message":"BCP tu cuenta fue bloqueada ingresa a <URL_DOMAIN:bcp-falso.xyz>"}'
```
