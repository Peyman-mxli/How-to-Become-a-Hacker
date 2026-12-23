# HTTP and FTP transfer evidence

[Classroom](README.md) | [Core lesson](../05-Analysis-in-Practice.md)

## HTTP
A GET identifies a requested resource. Inspect request host, URI, method, stream and matching response status/body. A 200 can still carry an error page or truncated content; 206 is partial content; 302 redirects; 404 indicates resource not found. Reassemble the stream and compare extracted length/hash with a trusted artifact. HTTP/2 and HTTP/3 require their own protocol fields and appropriate visibility; TLS normally hides application payload without authorized decryption.

## FTP
The control channel carries commands and replies, while the data channel conveys content. Look for RETR followed by data connection and completion reply (often 226). A 150 preliminary reply does not establish completion. Active and passive negotiations determine data endpoints, so TCP port 20 alone is insufficient. Wireshark `ftp-data` selects decoded data packets, not every potential FTP session. Inspect control and data separately. FTPS encrypts traffic; SFTP is SSH-based, not FTP.

## Safe artifact handling
Only extract inert synthetic files during learning. For real cases use approved isolated evidence storage, restricted access, hashes and non-execution controls. Wireshark File > Export Objects supports selected decoded protocols; which protocols are available depends on version. A hash of incomplete bytes is not a hash of the original file. Correlate with endpoint file creation and execution telemetry before alleging malware execution.

## Optional exercise
In Section 3 synthetic capture, identify HTTP request and response, record frame and stream numbers, find FTP control and data, and compare known fixture bytes. Do not contact the example hosts. [HTTP reference](https://www.wireshark.org/docs/dfref/h/http.html) · [Exporting data](https://www.wireshark.org/docs/wsug_html_chunked/ChIOExportSection.html) · [Zeek file logs](https://docs.zeek.org/en/current/reference/logs/files.html)
