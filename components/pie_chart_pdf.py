import matplotlib.pyplot as plt


def create_pie_chart(df):

    positive = len(df[df["sentiment"] == "Positive"])
    neutral = len(df[df["sentiment"] == "Neutral"])
    negative = len(df[df["sentiment"] == "Negative"])

    labels = ["Positive", "Neutral", "Negative"]
    sizes = [positive, neutral, negative]

    plt.figure(figsize=(5, 5))

    plt.pie(
        sizes,
        labels=labels,
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title("Sentiment Distribution")

    plt.savefig("pie_chart.png")

    plt.close()

    return "pie_chart.png"
