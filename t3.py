import requests,sys
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
try:
    r=requests.get("https://zhiliuai.org/robots.txt",timeout=25,headers={"user-agent":UA})
    print("GET",r.status_code,len(r.content),flush=True)
except Exception as e: print("GET ERR",e,flush=True)
try:
    r=requests.post("https://zhiliuai.org/admin/api/authentication/login",data={"email":"admin@zhiliuai.org","password":"x","captcha":"1234"},headers={"user-agent":UA,"referer":"https://zhiliuai.org/admin/authentication/login","origin":"https://zhiliuai.org"},timeout=25)
    print("POST",r.status_code,r.text[:200],flush=True)
except Exception as e: print("POST ERR",e,flush=True)
