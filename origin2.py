import requests, urllib3, subprocess
urllib3.disable_warnings()
IP="104.207.77.214"
print(subprocess.run("echo | openssl s_client -connect %s:443 -servername zhiliuai.org 2>/dev/null | openssl x509 -noout -subject -issuer -ext subjectAltName" % IP, shell=True, capture_output=True, text=True).stdout, flush=True)
tests=[
 ("http",80,"/",{"Host":"zhiliuai.org","X-Forwarded-Proto":"https"}),
 ("http",80,"/",{"Host":"zhiliuai.org","X-Forwarded-Proto":"https","X-Forwarded-For":"1.1.1.1"}),
 ("http",80,"/backup/",{"Host":"zhiliuai.org","X-Forwarded-Proto":"https"}),
 ("http",80,"/",{"Host":"104.207.77.214"}),
 ("http",80,"/",{"Host":"localhost"}),
 ("http",80,"/",{"Host":"www.zhiliuai.org"}),
 ("https",443,"/",{"Host":"zhiliuai.org"}),
]
for scheme,port,p,h in tests:
    url=f"{scheme}://{IP}:{port}{p}"
    try:
        r=requests.get(url,headers={**h,"User-Agent":"Mozilla/5.0"},timeout=10,verify=False,allow_redirects=False)
        print(scheme,port,p,h.get("Host"),h.get("X-Forwarded-Proto"),r.status_code,len(r.content),repr(r.headers.get("location")),repr(r.text[:60]),flush=True)
    except Exception as e:
        print(scheme,port,p,h.get("Host"),"ERR",str(e)[:80],flush=True)
