from flask import Flask, send_file, jsonify
from pathlib import Path

app = Flask(__name__)

DIAGRAM_PATH = Path("output/Finance Analyzer - Sequence Diagram.png")


@app.route("/diagram", methods=["GET"])
def get_diagram():
    if not DIAGRAM_PATH.exists():
        return jsonify({"error": "Diagram not found. Run `plantuml output/sequence_diagram.puml` first."}), 404
    return send_file(DIAGRAM_PATH, mimetype="image/png")


@app.route("/", methods=["GET"])
def index():
    return jsonify({
        "endpoints": {
            "GET /diagram": "Returns the sequence diagram as a PNG image"
        }
    })


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5050, debug=False)
