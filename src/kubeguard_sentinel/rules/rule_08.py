from kubeguard_sentinel.rules.base import BaseRule


class Rule08(BaseRule):
    rule_id = "KUBEGUARD_SENTINEL-008"
    title = 'Review Network policy control'
    severity = 'high'
    field = 'network_policy'
    operator = 'falsey'
    expected = 'Namespace has no network policy'
    description = 'Detects risky value for network_policy'
    remediation = 'Apply default-deny ingress and egress policies with explicit allowances.'
