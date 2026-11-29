# VoIP, SIP and defensive review

## VoIP and SIP
VoIP carries voice/multimedia over IP; applications may use proprietary protocols or WebRTC, not all SIP. SIP signaling commonly TCP/UDP 5060, TLS TCP 5061; H.323 H.225 call signaling TCP 1720, additional channels; media commonly RTP (SRTP protects media), dynamically negotiated. SIP user agent (UA), registrar, proxy, session description (SDP) negotiate media. INVITE initiates/modifies session; ACK acknowledges final INVITE response (not receipt of request); BYE terminates established dialog; CANCEL cancels pending request (not established call); REGISTER registers contacts; OPTIONS asks capabilities, may test availability. Registration optional to call flow. Illustrative final response 200 OK, provisional 180 Ringing, 100 Trying; 487 Request Terminated often after CANCEL; 401/407 authentication challenges not proof of user existence. 
```mermaid
sequenceDiagram
 A->>B: INVITE
 B-->>A: 100 Trying
 B-->>A: 180 Ringing
 B-->>A: 200 OK
 A->>B: ACK
 A-->>B: RTP / SRTP media
 A->>B: BYE
 B-->>A: 200 OK
```
SIP information disclosure: OPTIONS intended for capability discovery; exposed responses may reveal supported methods, codecs, software or availability. Response differences are not definitive evidence of user accounts. Avoid unauthorized enumeration, guessing credentials or probing third-party services. Defense: restrict signaling/configuration service access, authenticate, rate-limit, minimize unnecessary metadata, segment voice network, protect SIP TLS and SRTP separately, monitor approved logs. Source mentions Cisco CUCM phone configuration SEPxxxx.cnf; actual file naming varies (e.g. SEP<MAC>.cnf.xml), can include model, firmware and network settings; not proof of exposure or credential contents. Protect provisioning and configurations, no retrieval of actual device files. 

Free Asterisk https://www.asterisk.org/ and Wireshark https://www.wireshark.org/download.html; optional offline capture filters sip, rtp, rtcp. No installation, real calls, user enumeration or configuration retrieval. [IANA ports](https://www.iana.org/assignments/service-names-port-numbers), [IANA IP protocol numbers](https://www.iana.org/assignments/protocol-numbers/protocol-numbers.xhtml), [TCP RFC 9293](https://www.rfc-editor.org/rfc/rfc9293), [UDP RFC 768](https://www.rfc-editor.org/rfc/rfc768), [QUIC RFC 9000](https://www.rfc-editor.org/rfc/rfc9000), [ICMP RFC 792](https://www.rfc-editor.org/rfc/rfc792), [ICMPv6 RFC 4443](https://www.rfc-editor.org/rfc/rfc4443), [Source Quench RFC 6633](https://www.rfc-editor.org/rfc/rfc6633), [SIP RFC 3261](https://www.rfc-editor.org/rfc/rfc3261), [RTP RFC 3550](https://www.rfc-editor.org/rfc/rfc3550), [SRTP RFC 3711](https://www.rfc-editor.org/rfc/rfc3711), [IKEv2 RFC 7296](https://www.rfc-editor.org/rfc/rfc7296), [KINK RFC 4430](https://www.rfc-editor.org/rfc/rfc4430), [Linux traceroute manual](https://man7.org/linux/man-pages/man8/traceroute.8.html).