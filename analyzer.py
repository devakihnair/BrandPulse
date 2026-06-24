from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

analyzer = SentimentIntensityAnalyzer()

def analyze_articles(articles):
    results = []

    for article in articles:

        text = article["title"]

        score = analyzer.polarity_scores(text)["compound"]

        if score > 0.05:
            sentiment = "Positive"
        elif score < -0.05:
            sentiment = "Negative"
        else:
            sentiment = "Neutral"

        results.append({
            "title": text,
            "score": score,
            "sentiment": sentiment
        })

    return results
