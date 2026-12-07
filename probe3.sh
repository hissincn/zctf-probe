set -u
g(){ echo "== $1"; curl -s -m 12 -o /tmp/b -w "status=%{http_code} size=%{size_download} ct=%{content_type}\n" "$1"; head -c 220 /tmp/b | tr '\n' ' '; echo; }
g https://zhiliuai.org/install
g https://zhiliuai.org/install/index.php
g https://zhiliuai.org/install/index
g https://zhiliuai.org/kernel/Install/Lock
g https://zhiliuai.org/kernel/Install/Install.sql
g https://zhiliuai.org/admin/mcp/server
g "https://zhiliuai.org/user/api/index/query"
echo "== admin mcp POST"; curl -s -m 12 -X POST -H 'Content-Type: application/json' -H 'Authorization: Bearer test' -d '{"jsonrpc":"2.0","id":1,"method":"initialize"}' -w "\nstatus=%{http_code}\n" https://zhiliuai.org/admin/mcp/server | head -c 300
