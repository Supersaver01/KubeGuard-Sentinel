from kubeguard_sentinel.rules.base import BaseRule


class Rule09(BaseRule):
    rule_id = "KUBEGUARD_SENTINEL-009"
    title = 'Review Service account token control'
    severity = 'medium'
    field = 'service_account_token'
    operator = 'truthy'
    expected = 'Automatic service-account token mounting is enabled'
    description = 'Detects risky value for service_account_token'
    remediation = 'Disable token automount where the workload does not need Kubernetes API access.'
