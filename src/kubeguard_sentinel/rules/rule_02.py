from kubeguard_sentinel.rules.base import BaseRule


class Rule02(BaseRule):
    rule_id = "KUBEGUARD_SENTINEL-002"
    title = 'Review Run as non root control'
    severity = 'high'
    field = 'run_as_non_root'
    operator = 'falsey'
    expected = 'Workload may run as root'
    description = 'Detects risky value for run_as_non_root'
    remediation = 'Set runAsNonRoot and a non-zero runAsUser.'
