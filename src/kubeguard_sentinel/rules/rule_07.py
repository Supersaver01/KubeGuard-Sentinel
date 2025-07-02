from kubeguard_sentinel.rules.base import BaseRule


class Rule07(BaseRule):
    rule_id = "KUBEGUARD_SENTINEL-007"
    title = 'Review Resource limits control'
    severity = 'medium'
    field = 'resource_limits'
    operator = 'falsey'
    expected = 'CPU or memory limits are missing'
    description = 'Detects risky value for resource_limits'
    remediation = 'Define requests and limits to reduce noisy-neighbor and exhaustion risks.'
