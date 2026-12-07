import socket, sys, concurrent.futures
HOST="104.207.77.214"
PORTS=[21,22,25,80,443,873,888,1080,3000,3306,5432,6379,7001,8000,8008,8080,8081,8443,8888,9000,9090,9200,11211,27017,33060]
def chk(p):
    s=socket.socket(); s.settimeout(4)
    try:
        s.connect((HOST,p))
        try:
            s.settimeout(2); s.sendall(b"\r\n")
            d=s.recv(200)
        except Exception: d=b""
        return p, "OPEN", d[:120]
    except Exception as e:
        return p, "closed", str(e)[:40]
    finally:
        s.close()
with concurrent.futures.ThreadPoolExecutor(max_workers=25) as ex:
    for p,st,d in ex.map(chk,PORTS):
        print(p,st,d,flush=True)
