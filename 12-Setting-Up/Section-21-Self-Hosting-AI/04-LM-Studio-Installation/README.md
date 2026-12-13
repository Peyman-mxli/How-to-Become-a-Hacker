# LM Studio installation

## Windows 11
Review official requirements (x64 AVX2 support; runtime and GPU compatibility vary). Open https://lmstudio.ai/download, select Windows x64, verify installer source/publisher and license. Run official installer as directed; launch app, use default local configuration, do not enable remote server access. Native Windows is preferred for the learner over WSLg. No installation required for this theoretical section.

## Linux desktop
Official Linux builds are AppImage. Download correct architecture. In terminal:
```bash
cd ~/Downloads
ls -lh *AppImage
```
Then replace actual filename in:
```bash
chmod u+x ./LM-Studio-example.AppImage
./LM-Studio-example.AppImage
```
cd changes directory; ls lists matching files; -l long format, -h human sizes; chmod u+x adds owner execute permission; ./ launches current-directory file. Example filename deliberately placeholder. Source ./LM-Studio assumes exact filename. AppImage/FUSE and distribution support vary; use official guidance, never disable sandbox/OS protections simply to launch.

## Verify and troubleshoot
Open app, inspect version and runtime compatibility, Discover a small model, ensure disk space, download/load, prompt with harmless text. If model fails, lower context and offload, try CPU-compatible runtime, check actual free RAM and logs. If GPU unsupported, keep CPU path; do not install CUDA for AMD. Close app and stop server after practice; remove only unwanted model via app controls. No actual installation.
References https://lmstudio.ai/docs/app/system-requirements ; https://lmstudio.ai/docs/app/basics
