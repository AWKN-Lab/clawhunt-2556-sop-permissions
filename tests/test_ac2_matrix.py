"""AC2：README 附岗位 × 动作的权限矩阵表，与测试用例一一对应。

- 矩阵 8 个岗位 × 11 个动作 = 88 格，每格都有值；
- 每格都列出覆盖它的测试用例编号；
- 每条测试用例编号都出现在至少一格的映射里；
- README.md 包含 render_matrix_markdown() 输出的矩阵表全文（逐字一致）；
- 角色型动作的格值与 policy 判定一致。
"""

from pathlib import Path

from sop_permissions.cases import CASES, EXPECTED_ROLE_ACTIONS
from sop_permissions.matrix import (
    cell_case_ids,
    cell_value,
    matrix_rows,
    render_matrix_markdown,
)
from sop_permissions.model import ACTIONS, ROLES
from sop_permissions.policy import CONTEXT_ACTIONS

ROOT = Path(__file__).resolve().parents[1]


def test_matrix_is_8_roles_by_11_actions():
    rows = matrix_rows()
    assert len(rows) == 8
    assert len(ACTIONS) == 11
    for row in rows:
        assert len(row) == 12  # 岗位列 + 11 个动作列
        for value in row.values():
            assert value, "矩阵格为空"


def test_every_cell_has_cases_and_every_case_is_mapped():
    mapped: set[str] = set()
    for action in ACTIONS:
        for role in ROLES:
            ids = cell_case_ids(action, role)
            assert ids, f"{action.value} × {role.value} 格无对应测试用例"
            mapped.update(ids)
    all_ids = {c.case_id for c in CASES}
    assert mapped == all_ids, (
        f"映射与用例集不一致：映射多出 {sorted(mapped - all_ids)}，"
        f"未映射 {sorted(all_ids - mapped)}"
    )


def test_readme_contains_matrix_verbatim():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    rendered = render_matrix_markdown()
    assert rendered.strip() in readme, "README 里的矩阵表与渲染输出逐字不一致"


def test_role_based_cells_match_policy():
    # 格值对的不是 policy 自身，而是 cases.py 里写死的预期表；
    # policy 与预期表任一处改错都会变红。
    for action, allowed in EXPECTED_ROLE_ACTIONS.items():
        for role in ROLES:
            expected = "允许" if role in allowed else "拒绝"
            assert cell_value(action, role) == expected


def test_context_cells_are_conditional():
    for action in CONTEXT_ACTIONS:
        for role in ROLES:
            assert cell_value(action, role) == "条件允许"
