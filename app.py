from flask import Flask, render_template, request
from textblob import TextBlob

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    original_text = ""

    if request.method == 'POST':
        original_text = request.form.get('text')
        blob = TextBlob(original_text)
        polarity = round(blob.sentiment.polarity, 2)
        subjectivity = round(blob.sentiment.subjectivity, 2)

        # Determine sentiment
        if polarity > 0:
            sentiment = 'Positive'
            sentiment_values = {'positive': abs(polarity), 'negative': 0, 'neutral': 1 - abs(polarity)}
        elif polarity < 0:
            sentiment = 'Negative'
            sentiment_values = {'positive': 0, 'negative': abs(polarity), 'neutral': 1 - abs(polarity)}
        else:
            sentiment = 'Neutral'
            sentiment_values = {'positive': 0, 'negative': 0, 'neutral': 1}

        result = {
            'sentiment': sentiment,
            'polarity': polarity,
            'subjectivity': subjectivity,
            'positive': sentiment_values['positive'],
            'negative': sentiment_values['negative'],
            'neutral': sentiment_values['neutral'],
            'original': original_text   # ✅ FIXED: added original text
        }

    return render_template('index.html', result=result, original_text=original_text)

if __name__ == '__main__':
    app.run(debug=True)
