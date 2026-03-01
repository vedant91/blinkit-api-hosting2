from flask import Flask, jsonify
from flask_cors import CORS
import os
import sys

# Print Python path for debugging
print("Python path:", sys.path)
print("Current directory:", os.getcwd())
print("Files in directory:", os.listdir('.'))

app = Flask(__name__)
CORS(app)

# Simple dictionary with product names and Blinkit search terms
PRODUCTS = {
    "sanitary_pads": {
        "name": "Sanitary Pads",
        "blinkit_url": "https://blinkit.com/s/?q=sanitary%20pads"
    },
    "tampons": {
        "name": "Tampons",
        "blinkit_url": "https://blinkit.com/s/?q=tampons"
    },
    "period_pain_relief": {
        "name": "Period Pain Relief",
        "blinkit_url": "https://blinkit.com/s/?q=period%20pain%20relief"
    },
    "chocolate": {
        "name": "Dark Chocolate",
        "blinkit_url": "https://blinkit.com/s/?q=dark%20chocolate"
    },
    "intimate_wash": {
        "name": "Intimate Wash",
        "blinkit_url": "https://blinkit.com/s/?q=intimate%20wash"
    },
    "hot_water_bag": {
        "name": "Hot Water Bag",
        "blinkit_url": "https://blinkit.com/s/?q=hot%20water%20bag"
    }
}

TOP_5_IDS = ["sanitary_pads", "tampons", "period_pain_relief", "chocolate", "intimate_wash"]
COMBO_6_IDS = TOP_5_IDS + ["hot_water_bag"]

@app.route('/')
def home():
    return jsonify({
        "message": "Period Products Blinkit Links API",
        "endpoints": {
            "/api/top5": "Get links for top 5 products",
            "/api/combo6": "Get links for combo of 6 products",
            "/health": "Health check"
        }
    })

@app.route('/health')
def health():
    return jsonify({"status": "healthy", "environment": "docker"}), 200

@app.route('/api/top5')
def get_top5():
    products = []
    for pid in TOP_5_IDS:
        products.append({
            "id": pid,
            "name": PRODUCTS[pid]["name"],
            "blinkit_url": PRODUCTS[pid]["blinkit_url"]
        })
    return jsonify({"success": True, "products": products})

@app.route('/api/combo6')
def get_combo6():
    products = []
    for pid in COMBO_6_IDS:
        products.append({
            "id": pid,
            "name": PRODUCTS[pid]["name"],
            "blinkit_url": PRODUCTS[pid]["blinkit_url"]
        })
    return jsonify({"success": True, "products": products})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)