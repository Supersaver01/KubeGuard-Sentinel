from kubeguard_sentinel.rules.base import BaseRule


class Rule01(BaseRule):
    rule_id = "KUBEGUARD_SENTINEL-001"
    title = 'Review Privileged control'
    severity = 'critical'
    field = 'privileged'
    operator = 'truthy'
    expected = 'Container is configured as privileged'
    description = 'Detects risky value for privileged'
    remediation = 'Remove privileged mode and grant only the capabilities required.'
