import socket, ssl, http.client
IP="104.207.77.214"
def req(sni, host, path="/"):
    ctx=ssl.create_default_context(); ctx.check_hostname=False; ctx.verify_mode=ssl.CERT_NONE
    try:
        s=ctx.wrap_socket(socket.create_connection((IP,443),timeout=8), server_hostname=sni)
        c=http.client.HTTPConnection(IP,443,timeout=8); c.sock=s
        c.request("GET",path,headers={"Host":host,"User-Agent":"Mozilla/5.0","Connection":"close"})
        r=c.getresponse(); body=r.read(120)
        print(f"SNI={sni} Host={host} -> {r.status} {len(body)} {dict(r.getheaders()).get('location')} {body[:60]!r}",flush=True)
    except Exception as e:
        print(f"SNI={sni} Host={host} ERR {str(e)[:80]}",flush=True)
for sni,host in [("zhiliuai.org","zhiliuai.org"),("www.zhiliuai.org","www.zhiliuai.org"),("www.zhiliuai.org","zhiliuai.org"),("zhiliuai.org","www.zhiliuai.org"),("kyc.zhiliuai.org","kyc.zhiliuai.org")]:
    req(sni,host)
