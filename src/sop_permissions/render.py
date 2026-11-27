"""渲染证据快照（ClawHunt #2556，S3-SOP-018）。

写出 evidence/snapshots/matrix.md（权限矩阵表全文）与
evidence/snapshots/isolation.md（跨会所隔离场景快照）。
输出是确定性的：同一份代码重复渲染，文件字节一致。
"""

from __future__ import annotations

from pathlib import Path

from .cases import SITE_A, SITE_B
from .matrix import render_matrix_markdown
from .model import Instance, Role, Todo, User
from .policy import list_visible_instances, list_visible_todos

ROOT = Path(__file__).resolve().parents[2]
SNAP_DIR = ROOT / "evidence" / "snapshots"


def render_isolation_snapshot() -> str:
    instances = [
        Instance(instance_id="inst-a1", template_id="tpl-1", site_id=SITE_A),
        Instance(instance_id="inst-a2", template_id="tpl-2", site_id=SITE_A),
        Instance(instance_id="inst-b1", template_id="tpl-1", site_id=SITE_B),
    ]
    todos = [
        Todo(todo_id="todo-a1", instance_id="inst-a1", site_id=SITE_A, executor_id="u-exec-a"),
        Todo(todo_id="todo-b1", instance_id="inst-b1", site_id=SITE_B, executor_id="u-exec-b"),
    ]
    sup_a = User(user_id="u-sup-a", role=Role.OPS_SUPERVISOR, site_id=SITE_A)
    sup_b = User(user_id="u-sup-b", role=Role.OPS_SUPERVISOR, site_id=SITE_B)
    lines = [
        "# 跨会所隔离场景快照",
        "",
        "场景：会所 A 有实例 inst-a1、inst-a2 与待办 todo-a1；会所 B 有实例 inst-b1 与待办 todo-b1。",
        "",
        f"会所 A 的运营主管可见实例：{[i.instance_id for i in list_visible_instances(sup_a, instances)]}",
        f"会所 A 的运营主管可见待办：{[t.todo_id for t in list_visible_todos(sup_a, todos)]}",
        f"会所 B 的运营主管可见实例：{[i.instance_id for i in list_visible_instances(sup_b, instances)]}",
        f"会所 B 的运营主管可见待办：{[t.todo_id for t in list_visible_todos(sup_b, todos)]}",
        "",
        "结论：会所 A 的主管看不到会所 B 的实例与待办，反之亦然。",
        "",
    ]
    return "\n".join(lines)


def write_snapshots() -> list[Path]:
    SNAP_DIR.mkdir(parents=True, exist_ok=True)
    matrix_path = SNAP_DIR / "matrix.md"
    matrix_path.write_text(render_matrix_markdown(), encoding="utf-8")
    isolation_path = SNAP_DIR / "isolation.md"
    isolation_path.write_text(render_isolation_snapshot(), encoding="utf-8")
    return [matrix_path, isolation_path]


def main() -> int:
    for path in write_snapshots():
        print(f"wrote {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
