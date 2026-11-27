"""AC1：≥ 30 个权限测试用例全部通过（ClawHunt #2556，S3-SOP-018）。

72 条用例全部参数化自 cases.CASES；每条断言判定结果等于用例预期。
"""

import pytest

from sop_permissions.cases import CASES
from sop_permissions.policy import can


def test_case_count_at_least_30():
    assert len(CASES) >= 30, f"用例只有 {len(CASES)} 条，AC1 要求 ≥ 30 条"
    assert len({c.case_id for c in CASES}) == len(CASES), "用例编号重复"


@pytest.mark.parametrize("case", CASES, ids=[c.case_id for c in CASES])
def test_permission_case(case):
    got = can(
        case.user,
        case.action,
        todo=case.todo,
        template=case.template,
        instance=case.instance,
        object_id=case.object_id,
    )
    assert got is case.expected, f"{case.case_id}：{case.note}，判定得 {got}"
