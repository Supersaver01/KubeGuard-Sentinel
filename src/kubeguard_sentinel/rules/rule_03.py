from kubeguard_sentinel.rules.base import BaseRule


class Rule03(BaseRule):
    rule_id = "KUBEGUARD_SENTINEL-003"
    title = 'Review Read only root fs control'
    severity = 'medium'
    field = 'read_only_root_fs'
    operator = 'falsey'
    expected = 'Container root filesystem is writable'
    description = 'Detects risky value for read_only_root_fs'
    remediation = 'Enable readOnlyRootFilesystem and mount only required writable paths.'
