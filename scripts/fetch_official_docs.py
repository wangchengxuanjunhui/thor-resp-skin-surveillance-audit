import requests, hashlib, json
from pathlib import Path
out=Path(r"_src\round021_thor\_cache")
h={"User-Agent":"Mozilla/5.0"}
urls={
 "thor-background-quality-report.pdf":"https://www.hse.gov.uk/statistics/assets/docs/thor-background-quality-report.pdf",
 "asthma.pdf":"https://www.hse.gov.uk/statistics/assets/docs/asthma.pdf",
 "skin.pdf":"https://www.hse.gov.uk/statistics/assets/docs/skin.pdf",
}
rec={}
for name,u in urls.items():
    try:
        r=requests.get(u,headers=h,timeout=60)
        print(name, r.status_code, len(r.content), r.headers.get("content-type"))
        if r.status_code==200:
            (out/name).write_bytes(r.content)
            rec[name]={"url":u,"status":r.status_code,"bytes":len(r.content),"sha256":hashlib.sha256(r.content).hexdigest()}
    except Exception as e:
        print(name,"ERR",e)
        rec[name]={"url":u,"error":str(e)}
(out/"fetch_official_docs.json").write_text(json.dumps(rec,ensure_ascii=False,indent=1),encoding="utf-8")
