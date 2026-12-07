import requests, urllib3, json
urllib3.disable_warnings()
IP="104.207.77.214"
paths=["/","/backup/","/backup/db.sql","/robots.txt","/admin/","/install","/config/config.php","/runtime/","/.env","/index.php"]
for scheme,port in [("http",80),("https",443)]:
    for p in paths:
        url=f"{scheme}://{IP}:{port}{p}"
        try:
            r=requests.get(url,headers={"Host":"zhiliuai.org","User-Agent":"Mozilla/5.0"},timeout=8,verify=False,allow_redirects=False)
            print(scheme,port,p,r.status_code,len(r.content),repr(r.headers.get("server")),repr(r.headers.get("location")),repr(r.text[:80]),flush=True)
        except Exception as e:
            print(scheme,port,p,"ERR",str(e)[:80],flush=True)
