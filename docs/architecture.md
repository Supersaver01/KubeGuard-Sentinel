# Architecture

A defensive Kubernetes configuration auditor for manifests and normalized cluster inventories. It checks workload hardening, RBAC, network boundaries, service accounts and resource controls without exploiting or modifying a cluster.

The runtime follows a small pipeline: input adapter -> normalized asset model -> rule registry -> evaluator -> risk scoring -> deduplication -> report writer. Each stage is deterministic and independently testable.

## Trust boundaries

Input inventories are untrusted. Parsing validates types and limits payload sizes. Rule implementations are pure functions over normalized data. Report writers escape HTML and avoid embedding credentials. External integrations are intentionally represented by mock connectors.
