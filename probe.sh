set -u
for p in "$@"; do
  r=$(curl -s -m 15 -o /tmp/o -w "%{http_code} %{size_download}" "https://zhiliuai.org$p")
  c=$(head -c 60 /tmp/o | tr '\n' ' ' | tr -d '\r')
  echo "$p -> $r | $c"
done
