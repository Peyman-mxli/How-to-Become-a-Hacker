# Event pipelines, SIEM and response

[Class index](README.md)

Raw packets provide rich details while sensors and applications can produce structured event records. An example architecture:

```mermaid
flowchart LR
  A[Authorized capture] --> B[Protocol or flow metadata]
  B --> C[Normalize timestamps and fields]
  D[Endpoint and application logs] --> C
  C --> E[Search and dashboard]
  E --> F[Triage and investigate]
  F --> G[Approved response and monitoring]
```

Elastic Stack includes Elasticsearch for indexing/search, Kibana for exploration/visualization, and Logstash/Beats/integrations for ingestion (components depend on deployment). Free self-managed Basic features exist, but advanced capabilities and hosted services may cost money. Splunk is a SIEM/log analytics example; Splunk Free is limited to standalone use and 500 MB/day and lacks alerting and authentication according to vendor docs. Never expose an unauthenticated practice instance or rely on it for production security. No installation or paid service is needed; use the local file-based exercise below. For future approved deployments, follow the official version-matched installation guides, verify supported versions, limit binding to isolated interfaces, keep TLS/authentication enabled, and set retention/backups. No cloud account or license purchase.

## IDS versus IPS

IDS inspects and alerts; IPS is positioned to enforce blocking policies. Both may use signatures or anomaly logic; false positives, encrypted data and insufficient context are constraints. Validate alert severity and source against other evidence before isolating an asset or changing policies.

## Example event and optional free practice

```json
{"timestamp":"2026-01-01T00:00:00Z","asset_role":"test-client","src":"192.0.2.10","dst":"192.0.2.20","transport":"tcp","dst_port":80,"event":"initial_syn","source":"synthetic-fixture"}
```

Create a local CSV of fictional events from the fixture; group by source and destination port. Compare observed attempts to normal-role assumptions and verify a completed handshake before concluding an established connection. This is lightweight event analysis, not a full SIEM. No external ingestion.

## Follow-up and privacy

Log the initial question, collection point, evidence hash, time range, observations, alternatives, confidence and recommended owner. Apply a corrective change only under approval; compare health afterwards and monitor recurrence. Restrict capture/indices access, encrypt storage, redact exports and set an approved retention policy; don't publish secrets. For UniTrack/ProTrack-MX, use synthetic access-log samples; never ingest student identities into public learning repositories.

References: [Elastic free and paid subscription matrix](https://www.elastic.co/subscriptions), [self-managed plans](https://www.elastic.co/pricing/self-managed), [Splunk Free restrictions](https://help.splunk.com/en/data-management/splunk-enterprise-admin-manual/10.6/configure-splunk-licenses/about-splunk-free).
