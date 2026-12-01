# WSL filesystem and interoperability

[Lesson](../12-Windows-Subsystem-for-Linux.md) · [Microsoft filesystem guide](https://learn.microsoft.com/en-us/windows/wsl/filesystems) · [Permissions](https://learn.microsoft.com/en-us/windows/wsl/file-permissions)

Linux / is root; /home user files; /etc configuration; /usr programs; /var variable data; /proc and /sys kernel interfaces; /mnt mounts. Other directories and symlinks vary. Windows C:\ commonly appears at /mnt/c via DrvFs (not SMB C$); other drives may mount under /mnt. Quote paths with spaces. Bash:
~~~bash
ls /
ls /mnt/c
ls "/mnt/c/Program Files"
wslpath -u 'C:\Users\DemoUser\Documents'
wslpath -w '/mnt/c/Users/DemoUser/Documents'
~~~
Windows can browse \\wsl.localhost\<DistroName>\home or \\wsl$\<DistroName>\home; use actual distro name. explorer.exe . opens the directory in Explorer with interop enabled. Do not directly manipulate virtual disk backing files. Linux-intensive workloads benefit from Linux filesystem; existing Windows projects need not move. Windows ACLs and mount options constrain Linux permissions on Windows files; sudo/root is not Windows administrator elevation. Protect host files and credentials, do not run untrusted code. No file operations executed.
