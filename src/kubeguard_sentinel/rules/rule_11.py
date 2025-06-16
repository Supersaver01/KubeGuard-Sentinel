from kubeguard_sentinel.rules.base import BaseRule


class Rule11(BaseRule):
    rule_id = "KUBEGUARD_SENTINEL-011"
    title = 'Review Seccomp profile control'
    severity = 'medium'
    field = 'seccomp_profile'
    operator = 'missing'
    expected = None
    description = 'Detects risky value for seccomp_profile'
    remediation = 'Set an explicit RuntimeDefault or approved seccomp profile.'
