from flask import Flask, request, jsonify
from capture import capture
from compare import compare

app = Flask(__name__)

# Home route
@app.route('/')
def home():
    return "Smart Phishing Detector Backend Running"

# Prediction route
@app.route('/predict', methods=['GET'])
def predict():
    try:
        # Get URL from request
        url = request.args.get('url')

        if not url:
            return "Enter URL like: /predict?url=example.com"

        # Step 1: Capture screenshot
        capture(url)

        # Step 2: Compare images
        similarity = compare()

        # Step 3: URL analysis (basic phishing indicators)
        suspicious = any(word in url.lower() for word in [
            "login", "verify", "update", "@", "-", "secure", "account"
        ])

        # Step 4: Decision logic
        if similarity > 80 and suspicious:
            result = "⚠️ Phishing Website"
        elif similarity > 80:
            result = "✅ Legitimate Website"
        else:
            result = "⚠️ Different / Suspicious Website"

        # Final response
        return jsonify({
            "url": url,
            "result": result,
            "similarity": round(similarity, 2)
        })

    except Exception as e:
        return jsonify({
            "error": str(e)
        })


# Run server
if __name__ == '__main__':
    app.run(debug=True)