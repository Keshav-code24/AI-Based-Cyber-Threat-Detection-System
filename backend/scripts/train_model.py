from pathlib import Path
import sys, json
import numpy as np, pandas as pd, joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT))
FEATURES=["duration","src_bytes","dst_bytes","packet_count","failed_logins","syn_count","unique_dst_ports","connection_rate"]
LABELS=["Normal","DoS_DDoS","Port_Scan","Brute_Force","Botnet","Web_Attack"]
def dataset(n=6000,seed=42):
    r=np.random.default_rng(seed); rows=[]
    for label in LABELS:
        for _ in range(n//len(LABELS)):
            patterns={
            "Normal":[r.uniform(1,120),r.uniform(100,50000),r.uniform(100,70000),r.integers(2,500),r.integers(0,2),r.integers(0,80),r.integers(1,12),r.uniform(.1,15)],
            "DoS_DDoS":[r.uniform(0,10),r.uniform(0,3000),r.uniform(0,1500),r.integers(500,10000),r.integers(0,2),r.integers(500,10000),r.integers(1,8),r.uniform(100,3000)],
            "Port_Scan":[r.uniform(0,20),r.uniform(0,5000),r.uniform(0,3000),r.integers(10,300),r.integers(0,2),r.integers(1,150),r.integers(30,1000),r.uniform(10,250)],
            "Brute_Force":[r.uniform(1,90),r.uniform(100,10000),r.uniform(100,10000),r.integers(10,400),r.integers(5,100),r.integers(1,100),r.integers(1,15),r.uniform(1,80)],
            "Botnet":[r.uniform(0,60),r.uniform(0,15000),r.uniform(0,15000),r.integers(100,1500),r.integers(0,3),r.integers(50,700),r.integers(2,40),r.uniform(30,500)],
            "Web_Attack":[r.uniform(0,40),r.uniform(0,12000),r.uniform(0,12000),r.integers(5,300),r.integers(0,4),r.integers(0,100),r.integers(1,30),r.uniform(1,120)]}
            rows.append(patterns[label]+[label])
    df=pd.DataFrame(rows,columns=FEATURES+["label"])
    for col in FEATURES: df[col]=(df[col]+r.normal(0,max(float(df[col].std())*.015,.01),len(df))).clip(lower=0)
    return df.sample(frac=1,random_state=seed).reset_index(drop=True)
def main():
    out=ROOT/"models"; out.mkdir(exist_ok=True); data=ROOT/"data"; data.mkdir(exist_ok=True)
    df=dataset(); df.to_csv(data/"synthetic_training_data.csv",index=False)
    Xtr,Xte,ytr,yte=train_test_split(df[FEATURES],df.label,test_size=.2,random_state=42,stratify=df.label)
    m=RandomForestClassifier(n_estimators=160,random_state=42,class_weight="balanced"); m.fit(Xtr,ytr); p=m.predict(Xte)
    metrics={"accuracy":round(float(accuracy_score(yte,p)),4),"precision_weighted":round(float(precision_score(yte,p,average="weighted",zero_division=0)),4),"recall_weighted":round(float(recall_score(yte,p,average="weighted",zero_division=0)),4),"f1_weighted":round(float(f1_score(yte,p,average="weighted",zero_division=0)),4),"labels":LABELS,"confusion_matrix":confusion_matrix(yte,p,labels=LABELS).tolist(),"note":"Synthetic educational data only; not real-world security performance."}
    joblib.dump(m,out/"threat_model.joblib"); (out/"metrics.json").write_text(json.dumps(metrics,indent=2))
    print("Model trained. Holdout accuracy:",metrics["accuracy"])
if __name__=="__main__": main()
