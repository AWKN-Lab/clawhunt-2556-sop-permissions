"""SOP 权限矩阵与数据范围：领域模型（ClawHunt #2556，S3-SOP-018）。

只用虚构测试数据，不含真实个人信息与企业信息。
业务表统一含 org_id / site_id；本样品用 site_id 表达“会所”数据范围。
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class Role(str, Enum):
    """8 个岗位（任务描述原文顺序）。"""

    FRONT_DESK = "front_desk"  # 前台
    OPS_SPECIALIST = "ops_specialist"  # 运营专员
    MEMBER_MANAGER = "member_manager"  # 会员经理
    OPP_MANAGER = "opp_manager"  # 商机经理
    ADVISOR = "advisor"  # 招商顾问
    OPS_SUPERVISOR = "ops_supervisor"  # 运营主管
    KNOWLEDGE_ADMIN = "knowledge_admin"  # 知识管理员
    MANAGEMENT = "management"  # 管理层


ROLE_LABELS: dict[Role, str] = {
    Role.FRONT_DESK: "前台",
    Role.OPS_SPECIALIST: "运营专员",
    Role.MEMBER_MANAGER: "会员经理",
    Role.OPP_MANAGER: "商机经理",
    Role.ADVISOR: "招商顾问",
    Role.OPS_SUPERVISOR: "运营主管",
    Role.KNOWLEDGE_ADMIN: "知识管理员",
    Role.MANAGEMENT: "管理层",
}

ROLES: list[Role] = list(Role)


class Action(str, Enum):
    """11 个动作（任务描述原文拆分：待办开始 / 完成 / 跳过各算一个动作）。"""

    TEMPLATE_DRAFT_EDIT = "template_draft_edit"  # 模板草稿编辑
    TEMPLATE_PUBLISH = "template_publish"  # 发布
    TEMPLATE_DEACTIVATE = "template_deactivate"  # 停用
    TODO_START = "todo_start"  # 待办开始
    TODO_COMPLETE = "todo_complete"  # 待办完成
    TODO_SKIP = "todo_skip"  # 待办跳过
    INSTANCE_REASSIGN = "instance_reassign"  # 改派实例
    INSTANCE_CANCEL = "instance_cancel"  # 取消实例
    INSTANCE_MANUAL_START = "instance_manual_start"  # 手动发起实例
    FEEDBACK_HANDLE = "feedback_handle"  # 反馈处理
    TEAM_TODO_VIEW = "team_todo_view"  # 团队待办查看


ACTION_LABELS: dict[Action, str] = {
    Action.TEMPLATE_DRAFT_EDIT: "模板草稿编辑",
    Action.TEMPLATE_PUBLISH: "发布",
    Action.TEMPLATE_DEACTIVATE: "停用",
    Action.TODO_START: "待办开始",
    Action.TODO_COMPLETE: "待办完成",
    Action.TODO_SKIP: "待办跳过",
    Action.INSTANCE_REASSIGN: "改派实例",
    Action.INSTANCE_CANCEL: "取消实例",
    Action.INSTANCE_MANUAL_START: "手动发起实例",
    Action.FEEDBACK_HANDLE: "反馈处理",
    Action.TEAM_TODO_VIEW: "团队待办查看",
}

ACTIONS: list[Action] = list(Action)


@dataclass(frozen=True)
class User:
    user_id: str
    role: Role
    site_id: str  # 所属会所
    accessible_object_ids: frozenset[str] = frozenset()  # 有访问权的业务对象


@dataclass(frozen=True)
class Template:
    template_id: str
    owner_role: Role  # 模板负责岗位
    site_id: str


@dataclass(frozen=True)
class Instance:
    instance_id: str
    template_id: str
    site_id: str


@dataclass(frozen=True)
class Todo:
    todo_id: str
    instance_id: str
    site_id: str
    executor_id: str
    delegate_id: str | None = None


@dataclass(frozen=True)
class Case:
    """一条权限测试用例：动作 + 执行人 + 上下文 + 预期结果。"""

    case_id: str
    action: Action
    user: User
    expected: bool
    note: str
    todo: Todo | None = None
    template: Template | None = None
    instance: Instance | None = None
    object_id: str | None = None
