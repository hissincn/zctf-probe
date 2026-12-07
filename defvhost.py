import requests,re
IP="104.207.77.214"
r=requests.get(f"http://{IP}/",headers={"Host":"localhost","User-Agent":"Mozilla/5.0"},timeout=10)
print("STATUS",r.status_code,len(r.content))
print(r.text)
print("=== assets")
for m in set(re.findall(r'(?:src|href)="([^"]+)"',r.text)):
    print("ASSET",m)
    try:
        a=requests.get(f"http://{IP}{m}",headers={"Host":"localhost","User-Agent":"Mozilla/5.0"},timeout=10)
        print("  ->",a.status_code,len(a.content),a.headers.get("content-type"))
        open("/tmp/defasset_"+re.sub(r'[^A-Za-z0-9.]','_',m)[-60:],"wb").write(a.content)
    except Exception as e: print("  ERR",e)
