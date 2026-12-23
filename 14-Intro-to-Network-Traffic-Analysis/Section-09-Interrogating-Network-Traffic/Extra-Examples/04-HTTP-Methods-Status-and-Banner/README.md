# HTTP paths, response status and software claims

[Examples index](../README.md)

Prerequisite: companion original generator and verifier, running in a private directory. The expected results describe only training.pcap.

```bash
tcpdump -nn -X -r training.pcap 'tcp port 80'
tshark -n -r training.pcap -Y 'http.request' -T fields -e http.request.method -e http.request.uri
tshark -n -r training.pcap -Y 'http.response' -T fields -e http.response.code -e http.server
```
Expected GET /health, POST /report, statuses 200 and 201, banner TrainingHTTP/1.0. Counts tied: one of each; do not pretend there is a most-common winner. Note the banner is a fictional string and does not establish version truth. Inspect sequence context and avoid printing real credentials. This fixture has neither encrypted HTTP nor HTTP/3; a separate capture would be needed to study those.
