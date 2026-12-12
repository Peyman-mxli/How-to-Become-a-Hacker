# ExifTool — independent training chapter

[Library index](../../README.md) · [Section 4](../../../04-Linux.md)

## Definition and purpose
A Perl-based metadata reader/writer for many image, document, audio and video formats. Package name differs from the exiftool command.

## How it works
It parses metadata structures and reports tags such as file type, dimensions, dates and camera information. Tags can be missing or edited, so they do not independently prove origin. Some write operations alter files.

## Individual installation
On an owned compatible Debian-family system, inspect candidate and simulate first.
```bash
apt-cache policy libimage-exiftool-perl
apt-get -s install libimage-exiftool-perl
sudo apt install libimage-exiftool-perl
exiftool -ver
```
policy reports metadata; -s previews dependency changes; sudo elevates for installation; last line checks availability. Only install when needed and available. Never mix distro repositories. No actual install performed.

## Practical example
```bash
root=$(mktemp -d)
printf 'P3\n1 1\n255\n255 0 0\n' > "$root/training.ppm"
exiftool -FileType -ImageWidth -ImageHeight "$root/training.ppm"
```
mktemp makes scratch directory; printf creates a plain-text 1×1 red PPM image; ExifTool selects three tags without modifying file. Expected PPM and width/height 1 if installed parser supports this format. Otherwise use an owned synthetic PNG. Remove only the known file and empty directory after review.

## Troubleshooting and scope
If tags absent, check supported format and run read-only inspection. Do not publish GPS, author or serial metadata from personal files. Never confuse metadata modification with changing pixel content.

## Review
Identify prerequisites, inputs and expected outputs. Explain what the example does not establish. Record actual version and result only after execution. All expected outcomes are illustrative.

## References
- [Official project documentation](https://exiftool.org/)
- [Parrot software management](https://parrotsec.org/docs/configuration/parrot-software-management/)
