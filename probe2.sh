set -u
g(){ echo "== $1"; curl -s -m 12 -k -D /tmp/h -o /tmp/b -w "status=%{http_code} size=%{size_download} ct=%{content_type}\n" "$1"; head -c 200 /tmp/h | tr -d '\r'; echo; head -c 300 /tmp/b | tr '\n' ' '; echo; }
g https://kyc.zhiliuai.org/
g https://kyc.zhiliuai.org/admin/
g https://kyc.zhiliuai.org/login
g https://pay.zhiliuai.org/
g https://pay.zhiliuai.org/admin
g https://pay.zhiliuai.org/api/v1/config
g https://cdk.zhiliuai.org/api/v1/public/site
g https://cdk.zhiliuai.org/api/v1/setup/status
echo "== POST cdk admin login"; curl -s -m 12 -X POST -H 'Content-Type: application/json' -d '{"username":"admin","password":"admin"}' -w "\nstatus=%{http_code}\n" https://cdk.zhiliuai.org/api/v1/auth/admin/login | head -c 400
echo; echo "== cdk admin spa"; curl -s -m 12 -o /tmp/ca -w "status=%{http_code} size=%{size_download}\n" https://cdk.zhiliuai.org/admin; head -c 150 /tmp/ca
