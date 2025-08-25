from kubeguard_sentinel.rules.base import BaseRule


class Rule05(BaseRule):
    rule_id = "KUBEGUARD_SENTINEL-005"
    title = 'Review Host path mount control'
    severity = 'high'
    field = 'host_path_mount'
    operator = 'truthy'
    expected = 'Host filesystem path is mounted into the pod'
    description = 'Detects risky value for host_path_mount'
    remediation = 'Replace hostPath with scoped volumes or tightly controlled mounts.'
