from flask import Flask, request, jsonify
from flask_cors import CORS
import nltk
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.corpus import stopwords

# Download required data (only first time)
nltk.download('punkt')
nltk.download('stopwords')

app = Flask(__name__)
CORS(app)

# ✅ Test route
@app.route('/')
def home():
    return "Backend is running"

# ✅ Improved headline function
def generate_headline(text):
    if not text or text.strip() == "":
        return "No text provided"

    sentences = sent_tokenize(text)

    if len(sentences) == 0:
        return "Could not generate headline"

    words = word_tokenize(text)
    stop_words = set(stopwords.words('english'))

    freq = {}

    # word frequency
    for word in words:
        word = word.lower()
        if word not in stop_words and word.isalnum():
            freq[word] = freq.get(word, 0) + 1

    if not freq:
        return "Could not generate headline"

    sentence_scores = {}

    # sentence scoring
    for sent in sentences:
        for word in word_tokenize(sent.lower()):
            if word in freq:
                sentence_scores[sent] = sentence_scores.get(sent, 0) + freq[word]

    # best sentence
    best_sentence = max(sentence_scores, key=sentence_scores.get)

    return best_sentence

# ✅ API route
@app.route('/generate', methods=['POST'])
def generate():
    try:
        data = request.json

        if not data or 'text' not in data:
            return jsonify({
                'status': 'error',
                'message': 'No text provided'
            })

        text = data['text']

        headline = generate_headline(text)

        return jsonify({
            'status': 'success',
            'headline': headline
        })

    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        })

# ✅ Run server
if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)