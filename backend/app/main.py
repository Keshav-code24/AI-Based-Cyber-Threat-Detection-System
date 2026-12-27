from pathlib import Path
import io, json
import pandas as pd
from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from .schemas import FlowInput
from .ml import load_model, predict, FEATURES
from .storage import save, history
app=FastAPI(title="AI Cyber Threat Detection API",version="1.0.0")
app.add_middleware(CORSMiddleware,allow_origins=["http://localhost:5173","http://127.0.0.1:5173"],allow_methods=["*"],allow_headers=["*"])
@app.on_event("startup")
def startup(): load_model()
@app.get("/")
def root(): return {"message":"Cyber Threat Detection API","docs":"/docs"}
@app.get("/api/health")
def health(): return {"status":"ok","model_loaded":load_model() is not None}
def run(flow):
    try: result=predict(flow)
    except RuntimeError as e: raise HTTPException(503,str(e))
    record={"features":flow,**result}; save(record); return record
@app.post("/api/predict")
def one(x:FlowInput): return run(x.model_dump())
@app.post("/api/predict/batch")
def batch(rows:list[FlowInput]):
    if not rows or len(rows)>500: raise HTTPException(400,"Send 1 to 500 rows.")
    return {"results":[run(x.model_dump()) for x in rows]}
@app.post("/api/upload-csv")
async def csv(file:UploadFile=File(...)):
    if not file.filename.lower().endswith(".csv"): raise HTTPException(400,"Upload a CSV file.")
    raw=await file.read()
    if len(raw)>5*1024*1024: raise HTTPException(400,"CSV maximum size is 5 MB.")
    try: df=pd.read_csv(io.BytesIO(raw))
    except Exception: raise HTTPException(400,"Invalid CSV.")
    missing=[c for c in FEATURES if c not in df.columns]
    if missing: raise HTTPException(400,{"missing_columns":missing,"required_columns":FEATURES})
    if len(df)<1 or len(df)>500: raise HTTPException(400,"CSV must contain 1 to 500 rows.")
    results=[]
    for _,r in df[FEATURES].iterrows():
        values={k:(float(r[k]) if k in ["duration","src_bytes","dst_bytes","connection_rate"] else int(r[k])) for k in FEATURES}
        results.append(run(FlowInput(**values).model_dump()))
    return {"count":len(results),"results":results}
@app.get("/api/alerts")
def alerts(): return {"alerts":history(100)}
@app.get("/api/overview")
def overview():
    rows=history(1000); counts={}
    for r in rows:
        k=r.get("prediction","Unknown"); counts[k]=counts.get(k,0)+1
    return {"total_analyzed":len(rows),"threats_detected":sum(v for k,v in counts.items() if k!="Normal"),"normal_flows":counts.get("Normal",0),"threat_distribution":[{"name":k,"count":v} for k,v in counts.items()]}
@app.get("/api/metrics")
def metrics():
    p=Path(__file__).resolve().parents[1]/"models"/"metrics.json"
    return json.loads(p.read_text()) if p.exists() else {"available":False}
