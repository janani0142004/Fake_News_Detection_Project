from flask import Flask, render_template_string, request
import pickle

# ==========================================================
# Load the trained model and vectorizer
# ==========================================================
with open('model.pkl', 'rb') as f:
    model = pickle.load(f)
with open('vectorizer.pkl', 'rb') as f:
    vectorizer = pickle.load(f)

# Initialize Flask app
app = Flask(__name__)

# ==========================================================
# HTML Template (inline)
# ==========================================================
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Fake News Detector</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background-color: #f2f2f2;
            text-align: center;
            padding-top: 80px;
        }
        textarea {
            width: 60%;
            height: 120px;
            padding: 10px;
            font-size: 16px;
        }
        button {
            background-color: #4CAF50;
            color: white;
            font-size: 18px;
            padding: 10px 20px;
            border: none;
            border-radius: 8px;
            cursor: pointer;
        }
        button:hover {
            background-color: #45a049;
        }
        .result {
            font-size: 24px;
            margin-top: 30px;
            font-weight: bold;
        }
    </style>
</head>
<body>
    <h1>📰 Fake News Detection</h1>
    <form action="/predict" method="post">
        <textarea name="news" placeholder="Enter your news text here..."></textarea><br><br>
        <button type="submit">Predict</button>
    </form>
    {% if result %}
    <div class="result" style="color: {{ color }};">{{ result }}</div>
    {% endif %}
</body>
</html>
"""

# ==========================================================
# Routes
# ==========================================================
@app.route("/", methods=["GET"])
def index():
    """Display homepage."""
    return render_template_string(HTML_TEMPLATE)

@app.route("/predict", methods=["POST"])
def predict():
    """Handle prediction."""
    news = request.form.get("news", "").strip()

    # Handle empty input
    if not news:
        return render_template_string(HTML_TEMPLATE, result="⚠️ Please enter some text!", color="orange")

    # Transform input text and make prediction
    transformed_text = vectorizer.transform([news])
    prediction = model.predict(transformed_text)[0]

    # Interpret prediction result
    if prediction == 1:
        result_text = "🔴 This news is FAKE"
        color = "red"
    else:
        result_text = "🟢 This news is REAL"
        color = "green"

    # Debug log (visible in VS Code terminal)
    print(f"🧠 DEBUG → Prediction value: {prediction}, Message: {result_text}")

    # Return HTML page with result
    return render_template_string(HTML_TEMPLATE, result=result_text, color=color)

# ==========================================================
# Run Flask app
# ==========================================================
if __name__ == "__main__":
    app.run(debug=True)
ss
