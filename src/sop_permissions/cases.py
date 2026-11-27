"""权限测试用例集（ClawHunt #2556，S3-SOP-018）。

共 72 条：角色型动作 6 个 × 8 个岗位 = 48 条；
待办动作 3 个 × 6 种上下文 = 18 条；
手动发起 3 条；反馈处理 3 条。
每条用例都有唯一编号，README 权限矩阵表逐格列出对应编号（AC2 一一对应）。
"""

from __future__ import annotations

from .model import Action, Case, Instance, Role, Template, Todo, User

SITE_A = "site-a"  # 会所 A
SITE_B = "site-b"  # 会所 B

ROLE_CODES: dict[Role, str] = {
    Role.FRONT_DESK: "FRONT",
    Role.OPS_SPECIALIST: "SPEC",
    Role.MEMBER_MANAGER: "MEMBER",
    Role.OPP_MANAGER: "OPP",
    Role.ADVISOR: "ADVISOR",
    Role.OPS_SUPERVISOR: "SUP",
    Role.KNOWLEDGE_ADMIN: "ADMIN",
    Role.MANAGEMENT: "MGMT",
}

ACTION_CODES: dict[Action, str] = {
    Action.TEMPLATE_DRAFT_EDIT: "DRAFT",
    Action.TEMPLATE_PUBLISH: "PUB",
    Action.TEMPLATE_DEACTIVATE: "DEACT",
    Action.TODO_START: "START",
    Action.TODO_COMPLETE: "DONE",
    Action.TODO_SKIP: "SKIP",
    Action.INSTANCE_REASSIGN: "REASSIGN",
    Action.INSTANCE_CANCEL: "CANCEL",
    Action.INSTANCE_MANUAL_START: "MANUAL",
    Action.FEEDBACK_HANDLE: "FEEDBACK",
    Action.TEAM_TODO_VIEW: "TEAMVIEW",
}


def _user(role: Role, site: str = SITE_A, user_id: str | None = None) -> User:
    return User(
        user_id=user_id or f"u-{ROLE_CODES[role].lower()}",
        role=role,
        site_id=site,
    )


# 角色型动作的预期允许岗位（写死，与 policy.ROLE_ACTION_RULES 各自独立维护；
# test_ac2 用它核对矩阵格值，test_ac1 用它核对判定结果；两者任一处改错都会变红）。
EXPECTED_ROLE_ACTIONS: dict[Action, frozenset[Role]] = {
    Action.TEMPLATE_DRAFT_EDIT: frozenset(
        {Role.OPS_SPECIALIST, Role.OPS_SUPERVISOR, Role.KNOWLEDGE_ADMIN}),
    Action.TEMPLATE_PUBLISH: frozenset({Role.OPS_SUPERVISOR, Role.KNOWLEDGE_ADMIN}),
    Action.TEMPLATE_DEACTIVATE: frozenset({Role.OPS_SUPERVISOR, Role.KNOWLEDGE_ADMIN}),
    Action.INSTANCE_REASSIGN: frozenset({Role.OPS_SUPERVISOR}),
    Action.INSTANCE_CANCEL: frozenset({Role.OPS_SUPERVISOR}),
    Action.TEAM_TODO_VIEW: frozenset({Role.OPS_SUPERVISOR}),
}


def build_cases() -> list[Case]:
    cases: list[Case] = []

    # 角色型动作：6 个动作 × 8 个岗位 = 48 条。
    # 预期值取自本文件的 EXPECTED_ROLE_ACTIONS（写死，不从 policy.py 读），
    # 否则变异 policy 时预期会跟着变，测试就抓不住规则回归
    # （2026-11-27 变异自证 M1 初版失败的教训）。
    for action in (
        Action.TEMPLATE_DRAFT_EDIT,
        Action.TEMPLATE_PUBLISH,
        Action.TEMPLATE_DEACTIVATE,
        Action.INSTANCE_REASSIGN,
        Action.INSTANCE_CANCEL,
        Action.TEAM_TODO_VIEW,
    ):
        allowed = EXPECTED_ROLE_ACTIONS[action]
        for role in Role:
            cases.append(Case(
                case_id=f"TC-{ACTION_CODES[action]}-{ROLE_CODES[role]}",
                action=action,
                user=_user(role),
                expected=role in allowed,
                note=f"{role.value} 执行 {action.value}，预期 {'允许' if role in allowed else '拒绝'}",
            ))

    # 待办动作：3 个动作 × 6 种上下文 = 18 条
    todo_a = Todo(todo_id="todo-1", instance_id="inst-1", site_id=SITE_A,
                  executor_id="u-exec", delegate_id="u-delegate")
    todo_b = Todo(todo_id="todo-2", instance_id="inst-2", site_id=SITE_B,
                  executor_id="u-exec", delegate_id="u-delegate")
    contexts = [
        ("EXEC", User(user_id="u-exec", role=Role.OPS_SPECIALIST, site_id=SITE_A), todo_a, True, "执行人本会所"),
        ("DELEGATE", User(user_id="u-delegate", role=Role.FRONT_DESK, site_id=SITE_A), todo_a, True, "被委托人本会所"),
        ("OTHER", User(user_id="u-other", role=Role.OPS_SPECIALIST, site_id=SITE_A), todo_a, False, "同会所非执行人非被委托人"),
        ("SUP", User(user_id="u-sup", role=Role.OPS_SUPERVISOR, site_id=SITE_A), todo_a, False, "运营主管但不是执行人也不是被委托人"),
        ("MGMT", User(user_id="u-mgmt", role=Role.MANAGEMENT, site_id=SITE_A), todo_a, False, "管理层但不是执行人也不是被委托人"),
        ("XSITE", User(user_id="u-exec", role=Role.OPS_SPECIALIST, site_id=SITE_A), todo_b, False, "执行人在会所 A，待办在会所 B"),
    ]
    for action in (Action.TODO_START, Action.TODO_COMPLETE, Action.TODO_SKIP):
        for code, user, todo, expected, note in contexts:
            cases.append(Case(
                case_id=f"TC-{ACTION_CODES[action]}-{code}",
                action=action,
                user=user,
                todo=todo,
                expected=expected,
                note=f"{action.value}（{note}），预期 {'允许' if expected else '拒绝'}",
            ))

    # 手动发起实例：3 条
    inst_a = Instance(instance_id="inst-1", template_id="tpl-1", site_id=SITE_A)
    inst_b = Instance(instance_id="inst-2", template_id="tpl-1", site_id=SITE_B)
    cases.append(Case(
        case_id="TC-MANUAL-ACCESS", action=Action.INSTANCE_MANUAL_START,
        user=User(user_id="u-m1", role=Role.MEMBER_MANAGER, site_id=SITE_A,
                  accessible_object_ids=frozenset({"obj-1"})),
        instance=inst_a, object_id="obj-1", expected=True,
        note="对业务对象有访问权且同会所，预期允许",
    ))
    cases.append(Case(
        case_id="TC-MANUAL-NOACCESS", action=Action.INSTANCE_MANUAL_START,
        user=User(user_id="u-m2", role=Role.MEMBER_MANAGER, site_id=SITE_A,
                  accessible_object_ids=frozenset()),
        instance=inst_a, object_id="obj-1", expected=False,
        note="对业务对象无访问权，预期拒绝",
    ))
    cases.append(Case(
        case_id="TC-MANUAL-XSITE", action=Action.INSTANCE_MANUAL_START,
        user=User(user_id="u-m3", role=Role.MEMBER_MANAGER, site_id=SITE_A,
                  accessible_object_ids=frozenset({"obj-1"})),
        instance=inst_b, object_id="obj-1", expected=False,
        note="有对象访问权但实例在另一会所，预期拒绝",
    ))

    # 反馈处理：3 条（模板负责岗位为会员经理）
    tpl = Template(template_id="tpl-1", owner_role=Role.MEMBER_MANAGER, site_id=SITE_A)
    cases.append(Case(
        case_id="TC-FEEDBACK-OWNER", action=Action.FEEDBACK_HANDLE,
        user=_user(Role.MEMBER_MANAGER), template=tpl, expected=True,
        note="模板负责岗位本人处理反馈，预期允许",
    ))
    cases.append(Case(
        case_id="TC-FEEDBACK-NONOWNER", action=Action.FEEDBACK_HANDLE,
        user=_user(Role.OPS_SPECIALIST), template=tpl, expected=False,
        note="非模板负责岗位处理反馈，预期拒绝",
    ))
    cases.append(Case(
        case_id="TC-FEEDBACK-SUP", action=Action.FEEDBACK_HANDLE,
        user=_user(Role.OPS_SUPERVISOR), template=tpl, expected=False,
        note="运营主管不是模板负责岗位，处理反馈预期拒绝",
    ))

    return cases


CASES: list[Case] = build_cases()

# 动作 -> 该动作全部用例编号（矩阵映射用）
CASES_BY_ACTION: dict[Action, list[str]] = {}
for _case in CASES:
    CASES_BY_ACTION.setdefault(_case.action, []).append(_case.case_id)
