from flask import Flask, request, jsonify, render_template
from spam_detector import detect_spam
import os

# ──────────────────────────────────────────────────────────────────────────────
# SPAMSHIELD WEB COMMAND CENTER (HF Optimized)
# ──────────────────────────────────────────────────────────────────────────────

app = Flask(__name__)

@app.route("/")
def home():
    """Welcome to the main dashboard."""
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    """
    Receives an email message, cleans it, and runs it through the neural engine.
    """
    try:
        data = request.get_json()
        email = data.get("email", "").strip()
        
        if not email:
            return jsonify({"error": "No message provided"}), 400
            
        output = detect_spam(email)
        return jsonify(output)
        
    except Exception as e:
        print(f"⚠️ App Notice: {str(e)}")
        return jsonify({"error": "Neural engine is busy. Please try again."}), 500

if __name__ == "__main__":
    # Hugging Face Spaces expects the app to run on port 7860
    port = int(os.environ.get("PORT", 7860))
    print(f"\n🚀 SpamShield HF Active on port {port}")
    app.run(host="0.0.0.0", port=port)
