import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd
import io


def generate_trend_graph(sentiment_data):
    df = pd.DataFrame(sentiment_data)

    if df.empty:
        raise ValueError("No sentiment data")

    df["timestamp"] = pd.to_datetime(df["timestamp"])
    df["sentiment"] = df["sentiment"].astype(int)

    df.set_index("timestamp", inplace=True)

    monthly_counts = df.resample("M")["sentiment"].value_counts().unstack(fill_value=0)

    plt.figure(figsize=(8, 5))

    for sentiment_value in [-1, 0, 1]:
        if sentiment_value in monthly_counts.columns:
            plt.plot(
                monthly_counts.index,
                monthly_counts[sentiment_value],
                marker="o",
                label=str(sentiment_value)
            )

    plt.title("Monthly Sentiment Trend")
    plt.xlabel("Month")
    plt.ylabel("Count")
    plt.legend()

    img = io.BytesIO()
    plt.savefig(img, format="png")
    img.seek(0)
    plt.close()

    return img