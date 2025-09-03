from kubeguard_sentinel.rules.base import BaseRule


class Rule12(BaseRule):
    rule_id = "KUBEGUARD_SENTINEL-012"
    title = 'Review Liveness probe control'
    severity = 'low'
    field = 'liveness_probe'
    operator = 'falsey'
    expected = 'Container liveness probe is missing'
    description = 'Detects risky value for liveness_probe'
    remediation = 'Add a suitable liveness probe and verify its failure thresholds.'
