# Explained model answers — Networking Primer — Layers 5–7

[Practice exam](Exam.md) | [Classroom](../README.md)

Each numbered answer explains the reasoning, rather than merely naming a term. Equivalent technically sound language is acceptable. Questions and model answers are original, with fictional scenarios; they are not restricted HTB questions.

## 1. A client sends GET for a resource, receives 302, and then requests another URI. Is the first response confirmation of downloaded content?

**Model answer:** No. A redirect tells the client another location, and the subsequent response/body are needed to assess actual transfer.

## 2. A server returns 206 to a ranged request. Why might reconstructed bytes be incomplete?

**Model answer:** 206 represents partial content. Check Content-Range, other requests and capture completeness. A fragment is not necessarily the complete resource.

## 3. Explain what a passive observer can and cannot normally infer from correctly encrypted TLS traffic.

**Model answer:** It may see endpoints, times, packet lengths and available handshake metadata. Protected application contents require authorized decryption or endpoint logs; traffic size does not disclose a plaintext password.

## 4. Is a TLS 1.3 record containing application data necessarily an HTTP message?

**Model answer:** No. TLS is a security layer usable by multiple applications. Port or record type alone does not establish application protocol.

## 5. In passive FTP, why should a filter limited to the control port be considered incomplete?

**Model answer:** Control commands and responses use a separate connection from file data, whose endpoint is negotiated. Observe the negotiated data connection and correlate it with control.

## 6. An FTP server sends a preliminary 150 response but the capture ends immediately. What conclusion is supportable?

**Model answer:** The service signaled readiness to start a transfer. Completion, bytes delivered and endpoint file creation remain unknown without later data and suitable logs.

## 7. Differentiate SMB authentication failure from evidence of successful unauthorized file access.

**Model answer:** A failure records unsuccessful authentication or access attempt, depending on event schema. Demonstrating successful access requires success/audit events, share/path and identity context.

## 8. Why is SFTP not equivalent to FTP over TLS?

**Model answer:** SFTP is an SSH-based file-transfer protocol; FTPS secures FTP with TLS and retains FTP behavior. Different protocol analyzers and policies apply.

## References

- https://www.rfc-editor.org/rfc/rfc9110
- https://www.rfc-editor.org/rfc/rfc8446
