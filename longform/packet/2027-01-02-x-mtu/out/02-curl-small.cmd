laptop|curl -s -o /dev/null -m 6 -w "%{http_code}  %{size_download} bytes  %{time_total}s\n" http://203.0.113.80/index.html
