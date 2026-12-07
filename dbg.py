import time, json, requests, ocr3
BASE="https://zhiliuai.org"
CAP=BASE+"/user/captcha/image?action=adminLogin"
LOG=BASE+"/admin/api/authentication/login"
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
for i in range(6):
    s=requests.Session(); s.headers.update({"User-Agent":UA})
    t=time.time()
    try:
        r=s.get(CAP,timeout=8)
        print(f"cap {i} {r.status_code} {len(r.content)} {time.time()-t:.2f}s {r.headers.get('content-type')}",flush=True)
    except Exception as e:
        print(f"cap {i} ERR {type(e).__name__} {time.time()-t:.2f}s",flush=True); continue
    if not r.content.startswith(b'\x89PNG'):
        print("notpng",r.text[:100],flush=True); continue
    open('/tmp/c.png','wb').write(r.content)
    t=time.time()
    try:
        code,_=ocr3.read('/tmp/c.png'); print(f"ocr={code} {time.time()-t:.2f}s",flush=True)
    except Exception as e:
        print("ocrERR",e,flush=True); continue
    t=time.time()
    try:
        r2=s.post(LOG,data={"email":"admin@zhiliuai.org","password":f"zz{i}","captcha":code},timeout=15)
        print(f"post {i} {r2.status_code} {time.time()-t:.2f}s {r2.text[:120]}",flush=True)
    except Exception as e:
        print(f"post {i} ERR {type(e).__name__} {time.time()-t:.2f}s",flush=True)
