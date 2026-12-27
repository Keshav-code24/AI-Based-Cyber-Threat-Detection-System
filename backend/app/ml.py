from pathlib import Path
import joblib, pandas as pd
ROOT = Path(__file__).resolve().parents[1]
MODEL = ROOT / "models" / "threat_model.joblib"
FEATURES = ["duration","src_bytes","dst_bytes","packet_count","failed_logins","syn_count","unique_dst_ports","connection_rate"]
model = None
def load_model():
    global model
    if MODEL.exists(): model = joblib.load(MODEL)
    return model
def predict(flow):
    global model
    if model is None: load_model()
    if model is None: raise RuntimeError("Model missing. Run python scripts/train_model.py")
    x = pd.DataFrame([[flow[k] for k in FEATURES]], columns=FEATURES)
    label = str(model.predict(x)[0])
    confidence = float(max(model.predict_proba(x)[0]))
    severity = {"Normal":"Low","DoS_DDoS":"Critical","Port_Scan":"Medium","Brute_Force":"High","Botnet":"High","Web_Attack":"High"}.get(label,"Medium")
    return {"prediction":label,"confidence":round(confidence,4),"severity":severity}
