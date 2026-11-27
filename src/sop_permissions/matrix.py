"""权限矩阵表（ClawHunt #2556，S3-SOP-018）。

矩阵：8 个岗位 × 11 个动作，共 88 格。
格值：允许 / 拒绝 / 条件允许（判定依赖上下文，见格注）。
每格都列出对应的测试用例编号；每条用例都出现在至少一格的映射里（AC2 一一对应）。
"""

from __future__ import annotations

from .cases import CASES, CASES_BY_ACTION
from .model import ACTIONS, ACTION_LABELS, ROLES, ROLE_LABELS, Action, Role
from .policy import CONTEXT_ACTIONS, ROLE_ACTION_RULES

# 上下文型动作的格注
CONTEXT_NOTES: dict[Action, str] = {
    Action.TODO_START: "仅执行人/被委托人（同会所）",
    Action.TODO_COMPLETE: "仅执行人/被委托人（同会所）",
    Action.TODO_SKIP: "仅执行人/被委托人（同会所）",
    Action.INSTANCE_MANUAL_START: "须对业务对象有访问权（同会所）",
    Action.FEEDBACK_HANDLE: "仅模板负责岗位（同会所）",
}


def cell_value(action: Action, role: Role) -> str:
    """矩阵格值：角色型动作直接按岗位判定；上下文型动作标条件允许。"""
    if action in CONTEXT_ACTIONS:
        return "条件允许"
    return "允许" if role in ROLE_ACTION_RULES[action] else "拒绝"


def cell_case_ids(action: Action, role: Role) -> list[str]:
    """该格对应的测试用例编号。"""
    if action in CONTEXT_ACTIONS:
        return list(CASES_BY_ACTION[action])
    from .cases import ACTION_CODES, ROLE_CODES

    return [f"TC-{ACTION_CODES[action]}-{ROLE_CODES[role]}"]


def matrix_rows() -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    for role in ROLES:
        row: dict[str, str] = {"岗位": ROLE_LABELS[role]}
        for action in ACTIONS:
            value = cell_value(action, role)
            if action in CONTEXT_ACTIONS:
                row[ACTION_LABELS[action]] = f"{value}（{CONTEXT_NOTES[action]}）"
            else:
                row[ACTION_LABELS[action]] = value
        rows.append(row)
    return rows


def render_matrix_markdown() -> str:
    """渲染权限矩阵 Markdown 表（README 与快照共用同一份输出）。"""
    headers = ["岗位"] + [ACTION_LABELS[a] for a in ACTIONS]
    lines = [
        "# 岗位 × 动作权限矩阵表",
        "",
        "允许 = 该岗位可执行；拒绝 = 该岗位不可执行；条件允许 = 须满足格注里的上下文条件。",
        "",
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join(["---"] * len(headers)) + " |",
    ]
    for row in matrix_rows():
        lines.append("| " + " | ".join(row[h] for h in headers) + " |")
    lines += [
        "",
        "## 矩阵格与测试用例对应关系",
        "",
        "每格列出覆盖它的测试用例编号；上下文型动作（待办开始 / 完成 / 跳过、手动发起实例、反馈处理）"
        "的 6 / 6 / 6 / 3 / 3 条上下文用例覆盖全部 8 个岗位格。",
        "",
        "| 动作 | 岗位 | 格值 | 测试用例 |",
        "| --- | --- | --- | --- |",
    ]
    for action in ACTIONS:
        for role in ROLES:
            lines.append(
                f"| {ACTION_LABELS[action]} | {ROLE_LABELS[role]} | "
                f"{cell_value(action, role)} | {', '.join(cell_case_ids(action, role))} |"
            )
    lines.append("")
    lines.append(f"用例总数：{len(CASES)} 条（角色型 48 条，待办上下文 18 条，手动发起 3 条，反馈处理 3 条）。")
    lines.append("")
    return "\n".join(lines)
