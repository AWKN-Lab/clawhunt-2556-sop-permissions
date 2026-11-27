"""SOP 权限判定（ClawHunt #2556，S3-SOP-018）。

规则来源：任务描述“本单范围”一段。

- 模板草稿编辑：运营专员、运营主管、知识管理员（待确认，见 README“待确认问题”第 1 条；
  任务原文只明说发布与停用限运营主管与知识管理员，未明说草稿编辑的岗位范围）。
- 发布与停用：仅运营主管与知识管理员。
- 待办开始 / 完成 / 跳过：仅执行人或被委托人，且须在同一会所。
- 改派与取消实例：仅运营主管（“仅主管”按运营主管理解，见 README 待确认第 2 条）。
- 手动发起实例：须对业务对象有访问权，且实例会所与本人会所一致。
- 反馈处理：仅模板负责岗位，且须在同一会所。
- 团队待办查看：仅运营主管，且只看本会所。
- 数据范围：所有可见性一律先按 site_id 过滤（跨会所隔离）。
"""

from __future__ import annotations

from .model import Action, Instance, Role, Template, Todo, User

# 角色型动作：动作 -> 允许的岗位集合
DRAFT_EDIT_ROLES = frozenset({Role.OPS_SPECIALIST, Role.OPS_SUPERVISOR, Role.KNOWLEDGE_ADMIN})
PUBLISH_ROLES = frozenset({Role.OPS_SUPERVISOR, Role.KNOWLEDGE_ADMIN})
DEACTIVATE_ROLES = frozenset({Role.OPS_SUPERVISOR, Role.KNOWLEDGE_ADMIN})
REASSIGN_ROLES = frozenset({Role.OPS_SUPERVISOR})
CANCEL_ROLES = frozenset({Role.OPS_SUPERVISOR})
TEAM_TODO_VIEW_ROLES = frozenset({Role.OPS_SUPERVISOR})

ROLE_ACTION_RULES: dict[Action, frozenset[Role]] = {
    Action.TEMPLATE_DRAFT_EDIT: DRAFT_EDIT_ROLES,
    Action.TEMPLATE_PUBLISH: PUBLISH_ROLES,
    Action.TEMPLATE_DEACTIVATE: DEACTIVATE_ROLES,
    Action.INSTANCE_REASSIGN: REASSIGN_ROLES,
    Action.INSTANCE_CANCEL: CANCEL_ROLES,
    Action.TEAM_TODO_VIEW: TEAM_TODO_VIEW_ROLES,
}

# 上下文型动作：判定依赖待办 / 模板 / 业务对象，不只看岗位
CONTEXT_ACTIONS = frozenset({
    Action.TODO_START,
    Action.TODO_COMPLETE,
    Action.TODO_SKIP,
    Action.INSTANCE_MANUAL_START,
    Action.FEEDBACK_HANDLE,
})


def can(
    user: User,
    action: Action,
    *,
    todo: Todo | None = None,
    template: Template | None = None,
    instance: Instance | None = None,
    object_id: str | None = None,
) -> bool:
    """判定 user 是否可对给定上下文执行 action。"""
    if action in (Action.TODO_START, Action.TODO_COMPLETE, Action.TODO_SKIP):
        if todo is None:
            return False
        if user.site_id != todo.site_id:
            return False
        return user.user_id in {todo.executor_id, todo.delegate_id}

    if action is Action.INSTANCE_MANUAL_START:
        if instance is None or object_id is None:
            return False
        if user.site_id != instance.site_id:
            return False
        return object_id in user.accessible_object_ids

    if action is Action.FEEDBACK_HANDLE:
        if template is None:
            return False
        if user.site_id != template.site_id:
            return False
        return user.role is template.owner_role

    allowed = ROLE_ACTION_RULES.get(action)
    if allowed is None:
        return False
    return user.role in allowed


def list_visible_instances(user: User, instances: list[Instance]) -> list[Instance]:
    """实例可见性：只看本会所的实例（跨会所隔离）。"""
    return [inst for inst in instances if inst.site_id == user.site_id]


def list_visible_todos(user: User, todos: list[Todo]) -> list[Todo]:
    """待办可见性：本会所内，执行人 / 被委托人看自己的待办，
    运营主管看本会所团队待办；其余岗位看不到团队待办。"""
    visible: list[Todo] = []
    for todo in todos:
        if todo.site_id != user.site_id:
            continue
        if user.user_id in {todo.executor_id, todo.delegate_id}:
            visible.append(todo)
        elif user.role is Role.OPS_SUPERVISOR:
            visible.append(todo)
    return visible
