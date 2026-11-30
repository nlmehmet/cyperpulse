from flask import Flask, render_template, jsonify, request
from dotenv import load_dotenv
from core.fetcher import get_threats
from core.eda import clean_threats, get_stats
from core.ml_engine import train_isolation_forest, predict_anomalies, calculate_risk_score, get_model_metrics
from ai.chat import AIUnavailableError, ask_ai, generate_report
import pandas as pd

load_dotenv()

app = Flask(__name__)

# Global state
threat_cache = []
df_cache = pd.DataFrame()
model_cache = None
scaler_cache = None

def refresh_data():
    global threat_cache, df_cache, model_cache, scaler_cache
    threats = get_threats()
    df = clean_threats(threats)
    model, scaler = train_isolation_forest(df)
    df = predict_anomalies(df, model, scaler)
    df = calculate_risk_score(df)
    threat_cache = df.to_dict(orient="records")
    df_cache = df
    model_cache = model
    scaler_cache = scaler

@app.route("/")
def index():
    refresh_data()
    return render_template("dashboard.html")

@app.route("/api/threats")
def get_threat_data():
    threats = sorted(threat_cache, key=lambda x: x.get("risk_score", 0), reverse=True)
    metrics = get_model_metrics(df_cache)
    metrics["total_analyzed"] = len(threat_cache)
    return jsonify({
        "threats": threats[:50],
        "stats": get_stats(df_cache),
        "metrics": metrics
    })

@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True)
    question = data.get("question") if isinstance(data, dict) else None
    if not isinstance(question, str) or not question.strip() or len(question) > 2000:
        return jsonify({"error": "Geçerli bir soru girin (en fazla 2000 karakter)."}), 400
    try:
        response = ask_ai(question.strip(), threat_cache)
    except AIUnavailableError:
        return jsonify({"error": "AI servisi yapılandırılmadı."}), 503
    except Exception:
        return jsonify({"error": "AI servisi yanıt veremedi."}), 502
    return jsonify({"response": response})

@app.route("/api/report", methods=["POST"])
def report():
    metrics = get_model_metrics(df_cache)
    try:
        text = generate_report(threat_cache, metrics)
    except AIUnavailableError:
        return jsonify({"error": "AI servisi yapılandırılmadı."}), 503
    except Exception:
        return jsonify({"error": "AI servisi yanıt veremedi."}), 502
    return jsonify({"report": text})

@app.route("/api/refresh")
def refresh():
    refresh_data()
    return jsonify({"status": "ok", "total": len(threat_cache)})

if __name__ == "__main__":
    app.run(host='127.0.0.1', debug=False, port=5000)