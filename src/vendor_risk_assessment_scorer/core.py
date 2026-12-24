"""Core logic: Vendor Risk Assessment Scorer."""
SENSITIVITY={"critical":1.3,"high":1.15,"medium":1.0,"low":0.85}
def score_vendor(v):
    domains=v.get("domains",{})
    if not domains: raise ValueError("domains required")
    for k,val in domains.items():
        if not 0<=float(val)<=100: raise ValueError(f"domain {k} must be 0-100")
    avg=sum(float(x) for x in domains.values())/len(domains)
    risk=round(min(100,(100-avg)*SENSITIVITY.get(str(v.get("data_sensitivity","medium")).lower(),1.0)),1)
    tier="critical" if risk>=60 else "high" if risk>=40 else "medium" if risk>=20 else "low"
    return {"vendor":v.get("vendor",""),"domain_average_pct":round(avg,1),"risk_score":risk,"tier":tier,
            "weak_domains":[k for k,val in domains.items() if float(val)<60],
            "review_cadence":"quarterly" if tier in ("critical","high") else "annual"}
def analyze(vendors):
    rows=sorted((score_vendor(v) for v in vendors),key=lambda r:-r["risk_score"])
    return {"total":len(rows),"vendors":rows,
            "needs_remediation_plan":[r["vendor"] for r in rows if r["tier"] in ("critical","high")]}
