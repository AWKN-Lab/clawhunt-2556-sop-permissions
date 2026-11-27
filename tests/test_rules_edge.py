"""规则边界用例（ClawHunt #2556，S3-SOP-018）。

覆盖矩阵里最容易判错的边界：管理层不能发布、知识管理员能发布但不能改派、
被委托人能跳过但不能改派、主管不能动别人的待办，等等。
"""

from sop_permissions.cases import SITE_A
from sop_permissions.model import Action, Role, Template, Todo, User
from sop_permissions.policy import can


def _user(role: Role, user_id: str = "u-1") -> User:
    return User(user_id=user_id, role=role, site_id=SITE_A)


def test_management_cannot_publish():
    assert can(_user(Role.MANAGEMENT), Action.TEMPLATE_PUBLISH) is False


def test_knowledge_admin_can_publish_but_cannot_reassign():
    admin = _user(Role.KNOWLEDGE_ADMIN)
    assert can(admin, Action.TEMPLATE_PUBLISH) is True
    assert can(admin, Action.INSTANCE_REASSIGN) is False


def test_delegate_can_skip_but_cannot_reassign():
    todo = Todo(todo_id="t1", instance_id="i1", site_id=SITE_A,
                executor_id="u-exec", delegate_id="u-del")
    delegate = User(user_id="u-del", role=Role.FRONT_DESK, site_id=SITE_A)
    assert can(delegate, Action.TODO_SKIP, todo=todo) is True
    assert can(delegate, Action.INSTANCE_REASSIGN) is False


def test_supervisor_cannot_start_others_todo():
    todo = Todo(todo_id="t1", instance_id="i1", site_id=SITE_A, executor_id="u-exec")
    sup = User(user_id="u-sup", role=Role.OPS_SUPERVISOR, site_id=SITE_A)
    assert can(sup, Action.TODO_START, todo=todo) is False


def test_front_desk_cannot_edit_draft():
    assert can(_user(Role.FRONT_DESK), Action.TEMPLATE_DRAFT_EDIT) is False


def test_ops_specialist_can_edit_draft_but_cannot_publish():
    spec = _user(Role.OPS_SPECIALIST)
    assert can(spec, Action.TEMPLATE_DRAFT_EDIT) is True
    assert can(spec, Action.TEMPLATE_PUBLISH) is False


def test_supervisor_non_owner_cannot_handle_feedback():
    tpl = Template(template_id="tpl-1", owner_role=Role.MEMBER_MANAGER, site_id=SITE_A)
    sup = _user(Role.OPS_SUPERVISOR, "u-sup")
    assert can(sup, Action.FEEDBACK_HANDLE, template=tpl) is False


def test_manual_start_without_access_denied_even_for_supervisor():
    from sop_permissions.model import Instance

    inst = Instance(instance_id="i1", template_id="tpl-1", site_id=SITE_A)
    sup = _user(Role.OPS_SUPERVISOR, "u-sup")
    assert can(sup, Action.INSTANCE_MANUAL_START, instance=inst, object_id="obj-1") is False


def test_todo_action_without_todo_context_denied():
    assert can(_user(Role.OPS_SPECIALIST, "u-exec"), Action.TODO_COMPLETE) is False
