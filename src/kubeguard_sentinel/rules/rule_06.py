from kubeguard_sentinel.rules.base import BaseRule


class Rule06(BaseRule):
    rule_id = "KUBEGUARD_SENTINEL-006"
    title = 'Review Image tag control'
    severity = 'medium'
    field = 'image_tag'
    operator = 'eq'
    expected = 'latest'
    description = 'Detects risky value for image_tag'
    remediation = 'Pin images to immutable digests or explicit version tags.'
