from flask import Blueprint, request, jsonify
from app.services.model_service import sentiment_model

predict_bp = Blueprint("predict", __name__)

@predict_bp.route("/health")
def health():
    return jsonify({
        "status": "ok",
        "model_loaded": True,
        "vectorizer_loaded": True
    })


@predict_bp.route("/predict_with_timestamps", methods=["POST"])
def predict_with_timestamps():
    data = request.json
    comments_data = data.get("comments")

    if not comments_data:
        return jsonify({"error": "no comments"}), 400

    comments = []
    timestamps = []

    for c in comments_data:
        if not isinstance(c, dict):
            continue

        text = c.get("text") or c.get("comment") or ""
        timestamp = c.get("timestamp", "")

        if not text or not isinstance(text, str):
            continue

        comments.append(text)
        timestamps.append(timestamp)

    if not comments:
        return jsonify({"error": "no valid comments"}), 400

    preds = sentiment_model.predict(comments)

    result = [
        {
            "comment": c,
            "sentiment": str(p),
            "timestamp": t
        }
        for c, p, t in zip(comments, preds, timestamps)
    ]

    return jsonify(result)