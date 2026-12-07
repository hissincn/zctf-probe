import requests
IP="104.207.77.214"
hosts=["localhost","127.0.0.1","zhiliuai.org","www.zhiliuai.org","kyc.zhiliuai.org","pay.zhiliuai.org","cdk.zhiliuai.org","shop.zhiliuai.org","admin.zhiliuai.org","db.zhiliuai.org","mysql.zhiliuai.org","phpmyadmin.zhiliuai.org","pma.zhiliuai.org","api.zhiliuai.org","m.zhiliuai.org","test.zhiliuai.org","dev.zhiliuai.org","staging.zhiliuai.org","old.zhiliuai.org","internal.zhiliuai.org","manage.zhiliuai.org","ops.zhiliuai.org","status.zhiliuai.org","git.zhiliuai.org","grafana.zhiliuai.org","srv1.zhiliuai.org","104.207.77.214"]
for h in hosts:
    try:
        r=requests.get(f"http://{IP}/",headers={"Host":h,"User-Agent":"Mozilla/5.0"},timeout=8,allow_redirects=False)
        body=r.text[:200].replace("\n"," ")
        print(f"== {h} {r.status_code} {len(r.content)} ct={r.headers.get('content-type')} srv={r.headers.get('server')} loc={r.headers.get('location')} | {body}",flush=True)
    except Exception as e:
        print(h,"ERR",str(e)[:60],flush=True)
