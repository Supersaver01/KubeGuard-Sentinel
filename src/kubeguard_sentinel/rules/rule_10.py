from kubeguard_sentinel.rules.base import BaseRule


class Rule10(BaseRule):
    rule_id = "KUBEGUARD_SENTINEL-010"
    title = 'Review Rbac wildcard control'
    severity = 'critical'
    field = 'rbac_wildcard'
    operator = 'truthy'
    expected = 'RBAC role contains wildcard permissions'
    description = 'Detects risky value for rbac_wildcard'
    remediation = 'Replace wildcard verbs and resources with the minimum required permissions.'
