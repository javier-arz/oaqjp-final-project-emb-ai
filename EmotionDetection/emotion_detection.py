import requests
import json


def emotion_detector(text_to_analyze):
    # 1. Definir el endpoint de EmotionPredict y el header con el modelo
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}

    # 2. Crear el payload con text_to_analyze dentro de raw_document.text
    myobj = {"raw_document": {"text": text_to_analyze}}

    # 3. Enviar el POST con json= y headers=
    response = requests.post(url, json=myobj, headers=headers)

    # 4. Si el texto está vacío / inválido, la API responde 400 → devolver todo None
    if response.status_code == 400:
        return {
            "anger": None,
            "disgust": None,
            "fear": None,
            "joy": None,
            "sadness": None,
            "dominant_emotion": None,
        }

    # 5. Convertir el texto de la respuesta en un diccionario
    data = json.loads(response.text)
    scores = data["emotionPredictions"][0]["emotion"]

    # 6. Calcular la emoción dominante
    dominant = max(scores, key=scores.get)

    # 7. Devolver las cinco puntuaciones + dominant_emotion
    return {
        "anger": scores["anger"],
        "disgust": scores["disgust"],
        "fear": scores["fear"],
        "joy": scores["joy"],
        "sadness": scores["sadness"],
        "dominant_emotion": dominant,
    }