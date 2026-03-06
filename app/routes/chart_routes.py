from flask import Blueprint, request, send_file, jsonify
from app.utils.chart_utils import generate_pie_chart
from app.utils.trend_utils import generate_trend_graph
from app.utils.wordcloud_utils import generate_wordcloud

chart_bp = Blueprint("chart", __name__)

@chart_bp.route("/generate_chart", methods=["POST"])
def generate_chart():
    data = request.json
    sentiment_counts = data.get("sentiment_counts")

    if not sentiment_counts:
        return jsonify({"error": "No sentiment data"}), 400

    img = generate_pie_chart(sentiment_counts)

    return send_file(img, mimetype="image/png")
@chart_bp.route("/generate_trend_graph", methods=["POST"])
def generate_trend_graph_route():
    data = request.json
    sentiment_data = data.get("sentiment_data")

    if not sentiment_data:
        return jsonify({"error": "No sentiment data"}), 400

    try:
        img = generate_trend_graph(sentiment_data)
        return send_file(img, mimetype="image/png")
    except Exception as e:
        return jsonify({"error": str(e)}), 500
@chart_bp.route("/generate_wordcloud", methods=["POST"])
def generate_wordcloud_route():
    data = request.json
    comments = data.get("comments")

    if not comments:
        return jsonify({"error": "No comments"}), 400

    try:
        img = generate_wordcloud(comments)
        return send_file(img, mimetype="image/png")
    except Exception as e:
        return jsonify({"error": str(e)}), 500