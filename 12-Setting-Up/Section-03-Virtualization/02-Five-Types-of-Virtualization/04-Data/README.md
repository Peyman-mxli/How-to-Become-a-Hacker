# Type 4 of 5 — Data virtualization

[Section 3 learning library](../../README.md) · [Original lesson](../../../03-Virtualization.md)

Supplemental original training, researched December 12, 2026. All commands and outputs are illustrative unless explicitly stated otherwise. Use only owned, authorized disposable environments. No installation or runtime execution has been performed on the learner's computer.

## Definition
Data virtualization offers consumers a logical view or query interface over information from different sources without requiring all source data to be copied into a single database. A federation layer can map schemas, push filters to sources, combine results and enforce policy. Actual products may cache or materialize selected results; not all data access is zero-copy. It differs from storage virtualization (logical blocks) and ETL (extract, transform and load into a destination).

## Mechanism
Source A + source B → connectors and semantic mapping → query planner/access control → unified logical result. Schema names/types, units, freshness, consistency and permissions must be reconciled. Query pushdown can reduce transferred data, but cross-source joins can be slow. Access control must apply to the underlying source and unified view. A logical view is not a security boundary by itself.

## Setup
No server required for a beginner example. Python with the standard sqlite3 module can demonstrate a local logical view using two synthetic tables. This is an analogy for data virtualization, not full distributed federation. For enterprise deployment choose supported connectors, approved identities, least-privilege permissions, schemas, governance, freshness rules and monitoring before installing a federation platform; no paid platform required here.

## Practical example — in-memory database
Save as demo_data_view.py in a dedicated folder, run python demo_data_view.py (or python3 in Linux):
```python
import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE training_assets(id INTEGER, name TEXT);
CREATE TABLE training_status(id INTEGER, state TEXT);
INSERT INTO training_assets VALUES (1, 'Demo VM'), (2, 'Demo Service');
INSERT INTO training_status VALUES (1, 'Ready'), (2, 'Pending');
CREATE VIEW unified_training AS
SELECT a.name, s.state
FROM training_assets AS a JOIN training_status AS s ON a.id = s.id;
""")
for row in db.execute("SELECT name, state FROM unified_training ORDER BY name"):
    print(row)
db.close()
```

sqlite3 connects to an in-memory database; executescript creates synthetic tables and a view; JOIN matches IDs; AS labels tables; SELECT chooses properties; ORDER BY sorts; loop prints rows; close releases connection. Expected:
```text
('Demo Service', 'Pending')
('Demo VM', 'Ready')
```

No network, credentials or persistent database. The view is logical, computed from base tables. This example uses one database, not remote connectors. Change a synthetic state before querying to observe changed output. Clean up only the example file if desired.

## Troubleshooting and review
ImportError: Python build may lack sqlite3; use a supported Python distribution, don't download arbitrary binaries. Duplicate IDs can multiply joined rows; enforce keys in real schemas. Stale caches can obscure changes; document freshness. Data virtualization does not remove privacy or source access requirements. A SQL view is an analogy, not the whole technology.

## Official references
- [IBM virtualization categories](https://www.ibm.com/think/topics/virtualization)
- [Python sqlite3](https://docs.python.org/3/library/sqlite3.html)
- [SQLite CREATE VIEW](https://sqlite.org/lang_createview.html)
