# 🧠 Sentiment Analyzer Web App

A simple yet powerful sentiment analysis web application built using **Flask** and **TextBlob**. This project allows users to enter any text and receive a real-time analysis of its **sentiment**, including:

- Overall Sentiment (Positive, Negative, Neutral)
- Polarity Score
- Subjectivity Score
- Pie chart visualization of results

---

## 🚀 Features

- 📝 Text input with sentiment classification
- 📊 Pie chart visualization using Chart.js
- 🧠 Powered by TextBlob's NLP
- 🌒 Dark-themed "hacker-style" interface
- 🔄 Live reload without needing a page refresh
- ⚙️ Fully functional Flask backend

---

## 🛠️ Tech Stack

| Component     | Technology           |
|--------------|----------------------|
| Backend       | Python + Flask       |
| NLP Engine    | TextBlob             |
| Frontend      | HTML + CSS + Chart.js |
| Design Theme  | Hacker-style Dark UI |


## 🧪 How it Works

1. User enters text in the form.
2. The text is sent to the backend using POST.
3. The backend uses **TextBlob** to calculate:
   - **Polarity**: How positive or negative the text is.
   - **Subjectivity**: How subjective or opinionated the text is.
4. The result is returned along with a **pie chart**.

---

## 🧾 Example Output

- Input: `"I love how easy this app is to use!"`
- Sentiment: **Positive**
- Polarity: `0.75`
- Subjectivity: `0.6`

---

## 📦 Getting Started

### 1. Clone the Repository
```bash
git clone https://github.com/Deadshot690/sentiment-analyzer-flask.git
cd sentiment-analyzer-flask

### 2. Install Dependencies
bash
pip install -r requirements.txt

### 3. Run the App
bash
python app.py
Visit: http://127.0.0.1:5000 in your browser.

📁 Project Structure:

📦 sentiment-analyzer-flask/
├── app.py
├── requirements.txt
├── README.md
└── templates/
    └── index.html

✅ Requirements
Python 3.x
Flask
TextBlob
(Optional) Jupyter Notebook (for experimenting with sentiment analysis)

Install TextBlob (if not already):
bash
pip install textblob
python -m textblob.download_corpora

🧠 About TextBlob:
TextBlob is a Python library for processing textual data. It provides a simple API for diving into common natural language processing (NLP) tasks.

💡 Future Improvements:
Add multilingual sentiment analysis
Store analysis history using SQLite or Firebase
Deploy to Render or Heroku

🤝 Contributions:
Feel free to fork this repo and submit a PR if you'd like to improve anything or add features! 

🧑‍💻 Author:
Mohd Juned Md Taufik Bhojani
Email: junedbhojani61@gmail.com
