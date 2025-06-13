from kubeguard_sentinel.rules.base import BaseRule


class Rule04(BaseRule):
    rule_id = "KUBEGUARD_SENTINEL-004"
    title = 'Review Host network control'
    severity = 'high'
    field = 'host_network'
    operator = 'truthy'
    expected = 'Pod shares the host network namespace'
    description = 'Detects risky value for host_network'
    remediation = 'Disable hostNetwork unless a documented exception exists.'
