"""AC3：跨会所隔离用例通过（ClawHunt #2556，S3-SOP-018）。

会所 A 的主管看不到会所 B 的实例与待办，反之亦然；
其余岗位同样按会所隔离；跨会所的操作判定一律拒绝。
"""

from sop_permissions.cases import SITE_A, SITE_B
from sop_permissions.model import Action, Instance, Role, Todo, User
from sop_permissions.policy import can, list_visible_instances, list_visible_todos

INSTANCES = [
    Instance(instance_id="inst-a1", template_id="tpl-1", site_id=SITE_A),
    Instance(instance_id="inst-a2", template_id="tpl-2", site_id=SITE_A),
    Instance(instance_id="inst-b1", template_id="tpl-1", site_id=SITE_B),
]

TODOS = [
    Todo(todo_id="todo-a1", instance_id="inst-a1", site_id=SITE_A, executor_id="u-exec-a"),
    Todo(todo_id="todo-b1", instance_id="inst-b1", site_id=SITE_B, executor_id="u-exec-b"),
]


def test_supervisor_a_cannot_see_site_b_instances():
    sup_a = User(user_id="u-sup-a", role=Role.OPS_SUPERVISOR, site_id=SITE_A)
    seen = [i.instance_id for i in list_visible_instances(sup_a, INSTANCES)]
    assert seen == ["inst-a1", "inst-a2"]
    assert "inst-b1" not in seen


def test_supervisor_b_cannot_see_site_a_instances():
    sup_b = User(user_id="u-sup-b", role=Role.OPS_SUPERVISOR, site_id=SITE_B)
    seen = [i.instance_id for i in list_visible_instances(sup_b, INSTANCES)]
    assert seen == ["inst-b1"]


def test_supervisor_a_cannot_see_site_b_todos():
    sup_a = User(user_id="u-sup-a", role=Role.OPS_SUPERVISOR, site_id=SITE_A)
    seen = [t.todo_id for t in list_visible_todos(sup_a, TODOS)]
    assert seen == ["todo-a1"]
    assert "todo-b1" not in seen


def test_member_manager_a_cannot_see_site_b_instances():
    mgr_a = User(user_id="u-mgr-a", role=Role.MEMBER_MANAGER, site_id=SITE_A)
    seen = [i.instance_id for i in list_visible_instances(mgr_a, INSTANCES)]
    assert "inst-b1" not in seen


def test_executor_cannot_act_on_cross_site_todo():
    todo_b = TODOS[1]
    exec_b_in_a = User(user_id="u-exec-b", role=Role.OPS_SPECIALIST, site_id=SITE_A)
    assert can(exec_b_in_a, Action.TODO_COMPLETE, todo=todo_b) is False


def test_team_todo_view_returns_only_own_site():
    sup_a = User(user_id="u-sup-a", role=Role.OPS_SUPERVISOR, site_id=SITE_A)
    seen = [t.todo_id for t in list_visible_todos(sup_a, TODOS)]
    assert seen == ["todo-a1"]


def test_manual_start_cross_site_denied_even_with_object_access():
    inst_b = INSTANCES[2]
    user = User(user_id="u-m", role=Role.MEMBER_MANAGER, site_id=SITE_A,
                accessible_object_ids=frozenset({"obj-1"}))
    assert can(user, Action.INSTANCE_MANUAL_START, instance=inst_b, object_id="obj-1") is False


def test_feedback_cross_site_denied_even_for_owner_role():
    from sop_permissions.model import Template

    tpl_b = Template(template_id="tpl-1", owner_role=Role.MEMBER_MANAGER, site_id=SITE_B)
    owner_in_a = User(user_id="u-mgr-a", role=Role.MEMBER_MANAGER, site_id=SITE_A)
    assert can(owner_in_a, Action.FEEDBACK_HANDLE, template=tpl_b) is False
