import matplotlib
matplotlib.use('Agg')

import matplotlib.pyplot as plt
import io

def generate_pie_chart(sentiment_counts):
    labels = ['Positive', 'Neutral', 'Negative']
    sizes = [
        int(sentiment_counts.get('1', 0)),
        int(sentiment_counts.get('0', 0)),
        int(sentiment_counts.get('-1', 0))
    ]

    plt.figure(figsize=(6, 5))
    plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=140)
    plt.axis('equal')

    img = io.BytesIO()
    plt.savefig(img, format='png')
    img.seek(0)
    plt.close()

    return img