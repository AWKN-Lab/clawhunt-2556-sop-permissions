# 验收证据（ClawHunt #2556，S3-SOP-018）

## AC1：≥ 30 个权限测试用例全部通过

72 条权限用例全部通过（`tests/test_ac1_permission_cases.py`，参数化自 `cases.CASES`）：

- 角色型 48 条：6 个动作（模板草稿编辑、发布、停用、改派实例、取消实例、团队待办查看）× 8 个岗位
- 待办上下文 18 条：3 个动作（开始 / 完成 / 跳过）× 6 种上下文（执行人、被委托人、同会所其他人、非执行人主管、非执行人管理层、跨会所执行人）
- 手动发起实例 3 条：有对象访问权、无访问权、跨会所
- 反馈处理 3 条：模板负责岗位、非负责岗位、非负责岗位的主管

全量 pytest：95 passed（72 条 AC1 用例 + 计数断言 1 条 + AC2 矩阵 5 条 + AC3 隔离 8 条 + 规则边界 9 条），
Python 3.12.3，pytest 9.2.0，纯标准库 + pytest，无真实接口、无真实数据库。

## AC2：README 附岗位 × 动作的权限矩阵表，与测试用例一一对应

- 矩阵 8 个岗位 × 11 个动作 = 88 格，每格都有值（允许 / 拒绝 / 条件允许）。
- 每格列出覆盖它的测试用例编号；72 条用例编号全部出现在映射里，无一遗漏、无多余。
- README 里的矩阵表与 `render_matrix_markdown()` 输出逐字一致（`test_readme_contains_matrix_verbatim`）。
- 矩阵格值与 `cases.py` 里写死的预期表逐格核对（`test_role_based_cells_match_policy`）；
  预期表与 `policy.py` 各自独立维护，任一处改错都会变红。
- 快照：`evidence/snapshots/matrix.md`（与 README 里同一份输出）。

## AC3：跨会所隔离用例通过

8 条隔离用例全部通过（`tests/test_ac3_isolation.py`）：

- 会所 A 的运营主管可见实例只含 inst-a1、inst-a2，看不到会所 B 的 inst-b1；反之亦然。
- 会所 A 的运营主管可见待办只含 todo-a1，看不到会所 B 的 todo-b1。
- 会所 A 的会员经理看不到会所 B 的实例。
- 执行人不能操作另一会所的待办；团队待办查看只返回本会所；手动发起跨会所拒绝；
  反馈处理跨会所拒绝（即使是模板负责岗位本人）。
- 快照：`evidence/snapshots/isolation.md`。

## 变异自证（MUTATION CHECK: PASS）

- M1：发布权限放开到全部 8 个岗位后，前台发布用例 TC-PUB-FRONT 变红。
- M2：跨会所隔离过滤禁用后，会所 A 主管隔离用例变红。
- 变异只动临时复制件，本仓 `policy.py` SHA256 变异前后一致。
- 教训：初版 M1 未抓到回归，因为用例预期值是 import 时从 `policy.ROLE_ACTION_RULES`
  读的，变异后预期跟着变；已改成 `cases.py` 里写死的 `EXPECTED_ROLE_ACTIONS`，
  预期与规则各自独立，改后 M1 正常变红。

## 一键复跑

```bash
bash setup.sh
```

末尾打印 `SELFTEST: PASS`（渲染快照 + pytest + 变异自证 + MANIFEST 核验）。
原始日志见 `evidence/`：`pytest-20261127.log`、`mutation-20261127.log`、
`selftest-setup-sh-20261127.log`。
