# SecLists reference

[Lesson](../08-Web-Enumeration.md)

SecLists provides public lists for authorized testing: web content, DNS, usernames and other categories. Relevant source paths Discovery/Web-Content/common.txt and Discovery/DNS/namelist.txt. Git clone and apt are alternative methods, not both required:
```bash
git clone https://github.com/danielmiessler/SecLists.git
# Alternative if package exists:
sudo apt install seclists
```
Git clone downloads repository; apt package may be unavailable on standard Ubuntu. Directory names case-sensitive: source uses /usr/share/seclists/Discovery/Web-Content/common.txt and /usr/share/SecLists/Discovery/DNS/namelist.txt, not guaranteed actual locations. Check local path with ls or test -f before use. Clone only if needed, or use a small authored local list for owned practice. Official https://github.com/danielmiessler/SecLists ; https://github.com/danielmiessler/SecLists/blob/master/Discovery/Web-Content/common.txt. Do not use password lists or bulk guessing in this exercise. No download/install performed.
