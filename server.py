"""Servidor web Flask para la aplicación de detección de emociones."""

from flask import Flask, render_template, request
from EmotionDetection import emotion_detector

app = Flask(__name__)


@app.route("/")
def render_index_page():
    """Renderiza la página de inicio de la aplicación.

    Devuelve:
        str: El HTML renderizado de ``templates/index.html``.
    """
    return render_template("index.html")


@app.route("/emotionDetector")
def emotion_detector_route():
    """Analiza el texto recibido y devuelve las puntuaciones de emoción.

    Lee el parámetro de consulta ``textToAnalyze``, lo pasa por
    ``emotion_detector`` y formatea las puntuaciones resultantes junto con
    la emoción dominante como una respuesta de texto plano.

    Devuelve:
        str: Un mensaje con las cinco puntuaciones de emoción y la emoción
        dominante, o ``"Invalid text! Please try again!"`` cuando la entrada
        está vacía o es rechazada por el servicio (``dominant_emotion`` es
        ``None``).
    """
    text_to_analyze = request.args.get("textToAnalyze")
    result = emotion_detector(text_to_analyze)

    if result["dominant_emotion"] is None:
        return "Invalid text! Please try again!"

    return (
        "For the given statement, the system response is "
        f"'anger': {result['anger']}, "
        f"'disgust': {result['disgust']}, "
        f"'fear': {result['fear']}, "
        f"'joy': {result['joy']} and "
        f"'sadness': {result['sadness']}. "
        f"The dominant emotion is {result['dominant_emotion']}."
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
    