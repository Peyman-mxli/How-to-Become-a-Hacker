# Optional controlled loopback HTTP comparison

[Examples index](../README.md)

Use only a disposable directory containing an inert training text file. Do not serve your home folder or business files. On terminal A:
```bash
training_dir=$(mktemp -d)
printf 'HTB training status OK\n' > "$training_dir/status.txt"
python3 -m http.server 8765 --bind 127.0.0.1 --directory "$training_dir"
```
If port occupied, pick another approved unused local port; do not kill unknown services. Use Wireshark on the same platform's supported loopback adapter with capture filter `tcp port 8765` (only your own local service) and short stop condition. On terminal B, same network namespace:
```bash
curl --noproxy '*' http://127.0.0.1:8765/status.txt
```
Expected training text and HTTP GET/200 if captured; decoder may require Decode As HTTP for alternate port, document that decision. Loopback in Windows and WSL do not necessarily share capture interfaces. Stop capture then terminal A with Ctrl+C; keep original authorized capture private, remove only the generated status file and private temporary directory identified by training_dir if no longer needed. Never bind 0.0.0.0, use real sensitive data or disable browser HTTPS. This is optional supplemental practice, not the required public-web task. Not executed by the author.
