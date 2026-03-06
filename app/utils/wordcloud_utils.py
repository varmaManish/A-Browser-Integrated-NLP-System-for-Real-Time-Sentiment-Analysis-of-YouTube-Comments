from wordcloud import WordCloud
import matplotlib
matplotlib.use("Agg")

import io


def generate_wordcloud(comments):
    if not comments:
        raise ValueError("No comments provided")

    text = " ".join(comments)

    wc = WordCloud(
        width=800,
        height=400,
        background_color="black",
        max_words=150
    ).generate(text)

    img = io.BytesIO()
    wc.to_image().save(img, format="PNG")
    img.seek(0)

    return img