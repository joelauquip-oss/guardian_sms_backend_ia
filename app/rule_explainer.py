def get_reasons(clean_message: str, label: str, risk_score: float) -> list[str]:
    lower_text = clean_message.lower()
    reasons: list[str] = []

    checks = {
        "<url_domain:": "Contiene enlace web",
        "bloqueada": "Menciona cuenta bloqueada",
        "bloqueado": "Menciona cuenta bloqueada",
        "suspendida": "Menciona cuenta suspendida",
        "suspendido": "Menciona cuenta suspendida",
        "verificar": "Solicita verificación",
        "verifica": "Solicita verificación",
        "validar": "Solicita validación",
        "valida": "Solicita validación",
        "actualizar": "Solicita actualización de datos",
        "actualiza": "Solicita actualización de datos",
        "urgente": "Usa sentido de urgencia",
        "premio": "Ofrece premio o beneficio inesperado",
        "ganaste": "Indica premio o ganancia inesperada",
        "clave": "Menciona clave o credencial",
        "contraseña": "Menciona contraseña",
        "<code>": "Contiene código tokenizado",
        "tarjeta": "Menciona tarjeta",
        "cuenta": "Menciona cuenta",
    }

    for pattern, reason in checks.items():
        if pattern in lower_text and reason not in reasons:
            reasons.append(reason)

    if label == "phishing" and not reasons:
        reasons.append("El modelo ML identificó patrones similares a mensajes fraudulentos")

    if risk_score >= 0.75:
        reasons.append("Riesgo alto según probabilidad del modelo")

    return reasons
