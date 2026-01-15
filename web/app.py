# web/app.py
from flask import Flask, request, jsonify, render_template
from rdbms.engine import Engine

app = Flask(__name__)
engine = Engine()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/query", methods=["POST"])
def query():
    sql = request.json.get("sql")
    if not sql:
        return jsonify({"error": "No SQL provided"}), 400
    try:
        result = engine.execute(sql)
        return jsonify({"result": result if result is not None else []})
    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == "__main__":
    app.run(debug=True)
