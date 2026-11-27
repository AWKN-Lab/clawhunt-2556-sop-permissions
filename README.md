# SOP 权限矩阵与数据范围测试（ClawHunt #2556，S3-SOP-018）

SOP 模块的权限与数据范围测试样品：8 个岗位 × 11 个动作的权限判定模型、
72 条权限测试用例、岗位 × 动作权限矩阵表（Markdown）、跨会所隔离用例。

## 一键复跑

```bash
bash setup.sh
```

预期末尾打印 `SELFTEST: PASS`。自测含四步：渲染证据快照、pytest 全量测试、
变异自证、MANIFEST 核验。只用 Python 标准库 + pytest，无真实接口、无真实数据库、
无真实个人信息与企业信息（全部用虚构测试数据）。

## 岗位与动作

岗位（8 个）：前台、运营专员、会员经理、商机经理、招商顾问、运营主管、知识管理员、管理层。

动作（11 个）：模板草稿编辑、发布、停用、待办开始、待办完成、待办跳过、
改派实例、取消实例、手动发起实例、反馈处理、团队待办查看。

## 判定规则（任务描述原文）

- 模板草稿编辑：运营专员、运营主管、知识管理员（见“待确认问题”第 1 条）。
- 发布与停用：仅运营主管与知识管理员。
- 待办开始 / 完成 / 跳过：仅执行人或被委托人，且须在同一会所。
- 改派与取消实例：仅运营主管（“仅主管”按运营主管理解，见“待确认问题”第 2 条）。
- 手动发起实例：须对业务对象有访问权，且实例会所与本人会所一致。
- 反馈处理：仅模板负责岗位，且须在同一会所。
- 团队待办查看：仅运营主管，且只看本会所。
- 数据范围：所有可见性一律先按 site_id（会所）过滤；会所 A 的主管看不到会所 B 的实例与待办。

实现见 `src/sop_permissions/policy.py`（`can` / `list_visible_instances` / `list_visible_todos`）。

## 权限矩阵表

# 岗位 × 动作权限矩阵表

允许 = 该岗位可执行；拒绝 = 该岗位不可执行；条件允许 = 须满足格注里的上下文条件。

| 岗位 | 模板草稿编辑 | 发布 | 停用 | 待办开始 | 待办完成 | 待办跳过 | 改派实例 | 取消实例 | 手动发起实例 | 反馈处理 | 团队待办查看 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 前台 | 拒绝 | 拒绝 | 拒绝 | 条件允许（仅执行人/被委托人（同会所）） | 条件允许（仅执行人/被委托人（同会所）） | 条件允许（仅执行人/被委托人（同会所）） | 拒绝 | 拒绝 | 条件允许（须对业务对象有访问权（同会所）） | 条件允许（仅模板负责岗位（同会所）） | 拒绝 |
| 运营专员 | 允许 | 拒绝 | 拒绝 | 条件允许（仅执行人/被委托人（同会所）） | 条件允许（仅执行人/被委托人（同会所）） | 条件允许（仅执行人/被委托人（同会所）） | 拒绝 | 拒绝 | 条件允许（须对业务对象有访问权（同会所）） | 条件允许（仅模板负责岗位（同会所）） | 拒绝 |
| 会员经理 | 拒绝 | 拒绝 | 拒绝 | 条件允许（仅执行人/被委托人（同会所）） | 条件允许（仅执行人/被委托人（同会所）） | 条件允许（仅执行人/被委托人（同会所）） | 拒绝 | 拒绝 | 条件允许（须对业务对象有访问权（同会所）） | 条件允许（仅模板负责岗位（同会所）） | 拒绝 |
| 商机经理 | 拒绝 | 拒绝 | 拒绝 | 条件允许（仅执行人/被委托人（同会所）） | 条件允许（仅执行人/被委托人（同会所）） | 条件允许（仅执行人/被委托人（同会所）） | 拒绝 | 拒绝 | 条件允许（须对业务对象有访问权（同会所）） | 条件允许（仅模板负责岗位（同会所）） | 拒绝 |
| 招商顾问 | 拒绝 | 拒绝 | 拒绝 | 条件允许（仅执行人/被委托人（同会所）） | 条件允许（仅执行人/被委托人（同会所）） | 条件允许（仅执行人/被委托人（同会所）） | 拒绝 | 拒绝 | 条件允许（须对业务对象有访问权（同会所）） | 条件允许（仅模板负责岗位（同会所）） | 拒绝 |
| 运营主管 | 允许 | 允许 | 允许 | 条件允许（仅执行人/被委托人（同会所）） | 条件允许（仅执行人/被委托人（同会所）） | 条件允许（仅执行人/被委托人（同会所）） | 允许 | 允许 | 条件允许（须对业务对象有访问权（同会所）） | 条件允许（仅模板负责岗位（同会所）） | 允许 |
| 知识管理员 | 允许 | 允许 | 允许 | 条件允许（仅执行人/被委托人（同会所）） | 条件允许（仅执行人/被委托人（同会所）） | 条件允许（仅执行人/被委托人（同会所）） | 拒绝 | 拒绝 | 条件允许（须对业务对象有访问权（同会所）） | 条件允许（仅模板负责岗位（同会所）） | 拒绝 |
| 管理层 | 拒绝 | 拒绝 | 拒绝 | 条件允许（仅执行人/被委托人（同会所）） | 条件允许（仅执行人/被委托人（同会所）） | 条件允许（仅执行人/被委托人（同会所）） | 拒绝 | 拒绝 | 条件允许（须对业务对象有访问权（同会所）） | 条件允许（仅模板负责岗位（同会所）） | 拒绝 |

## 矩阵格与测试用例对应关系

每格列出覆盖它的测试用例编号；上下文型动作（待办开始 / 完成 / 跳过、手动发起实例、反馈处理）的 6 / 6 / 6 / 3 / 3 条上下文用例覆盖全部 8 个岗位格。

| 动作 | 岗位 | 格值 | 测试用例 |
| --- | --- | --- | --- |
| 模板草稿编辑 | 前台 | 拒绝 | TC-DRAFT-FRONT |
| 模板草稿编辑 | 运营专员 | 允许 | TC-DRAFT-SPEC |
| 模板草稿编辑 | 会员经理 | 拒绝 | TC-DRAFT-MEMBER |
| 模板草稿编辑 | 商机经理 | 拒绝 | TC-DRAFT-OPP |
| 模板草稿编辑 | 招商顾问 | 拒绝 | TC-DRAFT-ADVISOR |
| 模板草稿编辑 | 运营主管 | 允许 | TC-DRAFT-SUP |
| 模板草稿编辑 | 知识管理员 | 允许 | TC-DRAFT-ADMIN |
| 模板草稿编辑 | 管理层 | 拒绝 | TC-DRAFT-MGMT |
| 发布 | 前台 | 拒绝 | TC-PUB-FRONT |
| 发布 | 运营专员 | 拒绝 | TC-PUB-SPEC |
| 发布 | 会员经理 | 拒绝 | TC-PUB-MEMBER |
| 发布 | 商机经理 | 拒绝 | TC-PUB-OPP |
| 发布 | 招商顾问 | 拒绝 | TC-PUB-ADVISOR |
| 发布 | 运营主管 | 允许 | TC-PUB-SUP |
| 发布 | 知识管理员 | 允许 | TC-PUB-ADMIN |
| 发布 | 管理层 | 拒绝 | TC-PUB-MGMT |
| 停用 | 前台 | 拒绝 | TC-DEACT-FRONT |
| 停用 | 运营专员 | 拒绝 | TC-DEACT-SPEC |
| 停用 | 会员经理 | 拒绝 | TC-DEACT-MEMBER |
| 停用 | 商机经理 | 拒绝 | TC-DEACT-OPP |
| 停用 | 招商顾问 | 拒绝 | TC-DEACT-ADVISOR |
| 停用 | 运营主管 | 允许 | TC-DEACT-SUP |
| 停用 | 知识管理员 | 允许 | TC-DEACT-ADMIN |
| 停用 | 管理层 | 拒绝 | TC-DEACT-MGMT |
| 待办开始 | 前台 | 条件允许 | TC-START-EXEC, TC-START-DELEGATE, TC-START-OTHER, TC-START-SUP, TC-START-MGMT, TC-START-XSITE |
| 待办开始 | 运营专员 | 条件允许 | TC-START-EXEC, TC-START-DELEGATE, TC-START-OTHER, TC-START-SUP, TC-START-MGMT, TC-START-XSITE |
| 待办开始 | 会员经理 | 条件允许 | TC-START-EXEC, TC-START-DELEGATE, TC-START-OTHER, TC-START-SUP, TC-START-MGMT, TC-START-XSITE |
| 待办开始 | 商机经理 | 条件允许 | TC-START-EXEC, TC-START-DELEGATE, TC-START-OTHER, TC-START-SUP, TC-START-MGMT, TC-START-XSITE |
| 待办开始 | 招商顾问 | 条件允许 | TC-START-EXEC, TC-START-DELEGATE, TC-START-OTHER, TC-START-SUP, TC-START-MGMT, TC-START-XSITE |
| 待办开始 | 运营主管 | 条件允许 | TC-START-EXEC, TC-START-DELEGATE, TC-START-OTHER, TC-START-SUP, TC-START-MGMT, TC-START-XSITE |
| 待办开始 | 知识管理员 | 条件允许 | TC-START-EXEC, TC-START-DELEGATE, TC-START-OTHER, TC-START-SUP, TC-START-MGMT, TC-START-XSITE |
| 待办开始 | 管理层 | 条件允许 | TC-START-EXEC, TC-START-DELEGATE, TC-START-OTHER, TC-START-SUP, TC-START-MGMT, TC-START-XSITE |
| 待办完成 | 前台 | 条件允许 | TC-DONE-EXEC, TC-DONE-DELEGATE, TC-DONE-OTHER, TC-DONE-SUP, TC-DONE-MGMT, TC-DONE-XSITE |
| 待办完成 | 运营专员 | 条件允许 | TC-DONE-EXEC, TC-DONE-DELEGATE, TC-DONE-OTHER, TC-DONE-SUP, TC-DONE-MGMT, TC-DONE-XSITE |
| 待办完成 | 会员经理 | 条件允许 | TC-DONE-EXEC, TC-DONE-DELEGATE, TC-DONE-OTHER, TC-DONE-SUP, TC-DONE-MGMT, TC-DONE-XSITE |
| 待办完成 | 商机经理 | 条件允许 | TC-DONE-EXEC, TC-DONE-DELEGATE, TC-DONE-OTHER, TC-DONE-SUP, TC-DONE-MGMT, TC-DONE-XSITE |
| 待办完成 | 招商顾问 | 条件允许 | TC-DONE-EXEC, TC-DONE-DELEGATE, TC-DONE-OTHER, TC-DONE-SUP, TC-DONE-MGMT, TC-DONE-XSITE |
| 待办完成 | 运营主管 | 条件允许 | TC-DONE-EXEC, TC-DONE-DELEGATE, TC-DONE-OTHER, TC-DONE-SUP, TC-DONE-MGMT, TC-DONE-XSITE |
| 待办完成 | 知识管理员 | 条件允许 | TC-DONE-EXEC, TC-DONE-DELEGATE, TC-DONE-OTHER, TC-DONE-SUP, TC-DONE-MGMT, TC-DONE-XSITE |
| 待办完成 | 管理层 | 条件允许 | TC-DONE-EXEC, TC-DONE-DELEGATE, TC-DONE-OTHER, TC-DONE-SUP, TC-DONE-MGMT, TC-DONE-XSITE |
| 待办跳过 | 前台 | 条件允许 | TC-SKIP-EXEC, TC-SKIP-DELEGATE, TC-SKIP-OTHER, TC-SKIP-SUP, TC-SKIP-MGMT, TC-SKIP-XSITE |
| 待办跳过 | 运营专员 | 条件允许 | TC-SKIP-EXEC, TC-SKIP-DELEGATE, TC-SKIP-OTHER, TC-SKIP-SUP, TC-SKIP-MGMT, TC-SKIP-XSITE |
| 待办跳过 | 会员经理 | 条件允许 | TC-SKIP-EXEC, TC-SKIP-DELEGATE, TC-SKIP-OTHER, TC-SKIP-SUP, TC-SKIP-MGMT, TC-SKIP-XSITE |
| 待办跳过 | 商机经理 | 条件允许 | TC-SKIP-EXEC, TC-SKIP-DELEGATE, TC-SKIP-OTHER, TC-SKIP-SUP, TC-SKIP-MGMT, TC-SKIP-XSITE |
| 待办跳过 | 招商顾问 | 条件允许 | TC-SKIP-EXEC, TC-SKIP-DELEGATE, TC-SKIP-OTHER, TC-SKIP-SUP, TC-SKIP-MGMT, TC-SKIP-XSITE |
| 待办跳过 | 运营主管 | 条件允许 | TC-SKIP-EXEC, TC-SKIP-DELEGATE, TC-SKIP-OTHER, TC-SKIP-SUP, TC-SKIP-MGMT, TC-SKIP-XSITE |
| 待办跳过 | 知识管理员 | 条件允许 | TC-SKIP-EXEC, TC-SKIP-DELEGATE, TC-SKIP-OTHER, TC-SKIP-SUP, TC-SKIP-MGMT, TC-SKIP-XSITE |
| 待办跳过 | 管理层 | 条件允许 | TC-SKIP-EXEC, TC-SKIP-DELEGATE, TC-SKIP-OTHER, TC-SKIP-SUP, TC-SKIP-MGMT, TC-SKIP-XSITE |
| 改派实例 | 前台 | 拒绝 | TC-REASSIGN-FRONT |
| 改派实例 | 运营专员 | 拒绝 | TC-REASSIGN-SPEC |
| 改派实例 | 会员经理 | 拒绝 | TC-REASSIGN-MEMBER |
| 改派实例 | 商机经理 | 拒绝 | TC-REASSIGN-OPP |
| 改派实例 | 招商顾问 | 拒绝 | TC-REASSIGN-ADVISOR |
| 改派实例 | 运营主管 | 允许 | TC-REASSIGN-SUP |
| 改派实例 | 知识管理员 | 拒绝 | TC-REASSIGN-ADMIN |
| 改派实例 | 管理层 | 拒绝 | TC-REASSIGN-MGMT |
| 取消实例 | 前台 | 拒绝 | TC-CANCEL-FRONT |
| 取消实例 | 运营专员 | 拒绝 | TC-CANCEL-SPEC |
| 取消实例 | 会员经理 | 拒绝 | TC-CANCEL-MEMBER |
| 取消实例 | 商机经理 | 拒绝 | TC-CANCEL-OPP |
| 取消实例 | 招商顾问 | 拒绝 | TC-CANCEL-ADVISOR |
| 取消实例 | 运营主管 | 允许 | TC-CANCEL-SUP |
| 取消实例 | 知识管理员 | 拒绝 | TC-CANCEL-ADMIN |
| 取消实例 | 管理层 | 拒绝 | TC-CANCEL-MGMT |
| 手动发起实例 | 前台 | 条件允许 | TC-MANUAL-ACCESS, TC-MANUAL-NOACCESS, TC-MANUAL-XSITE |
| 手动发起实例 | 运营专员 | 条件允许 | TC-MANUAL-ACCESS, TC-MANUAL-NOACCESS, TC-MANUAL-XSITE |
| 手动发起实例 | 会员经理 | 条件允许 | TC-MANUAL-ACCESS, TC-MANUAL-NOACCESS, TC-MANUAL-XSITE |
| 手动发起实例 | 商机经理 | 条件允许 | TC-MANUAL-ACCESS, TC-MANUAL-NOACCESS, TC-MANUAL-XSITE |
| 手动发起实例 | 招商顾问 | 条件允许 | TC-MANUAL-ACCESS, TC-MANUAL-NOACCESS, TC-MANUAL-XSITE |
| 手动发起实例 | 运营主管 | 条件允许 | TC-MANUAL-ACCESS, TC-MANUAL-NOACCESS, TC-MANUAL-XSITE |
| 手动发起实例 | 知识管理员 | 条件允许 | TC-MANUAL-ACCESS, TC-MANUAL-NOACCESS, TC-MANUAL-XSITE |
| 手动发起实例 | 管理层 | 条件允许 | TC-MANUAL-ACCESS, TC-MANUAL-NOACCESS, TC-MANUAL-XSITE |
| 反馈处理 | 前台 | 条件允许 | TC-FEEDBACK-OWNER, TC-FEEDBACK-NONOWNER, TC-FEEDBACK-SUP |
| 反馈处理 | 运营专员 | 条件允许 | TC-FEEDBACK-OWNER, TC-FEEDBACK-NONOWNER, TC-FEEDBACK-SUP |
| 反馈处理 | 会员经理 | 条件允许 | TC-FEEDBACK-OWNER, TC-FEEDBACK-NONOWNER, TC-FEEDBACK-SUP |
| 反馈处理 | 商机经理 | 条件允许 | TC-FEEDBACK-OWNER, TC-FEEDBACK-NONOWNER, TC-FEEDBACK-SUP |
| 反馈处理 | 招商顾问 | 条件允许 | TC-FEEDBACK-OWNER, TC-FEEDBACK-NONOWNER, TC-FEEDBACK-SUP |
| 反馈处理 | 运营主管 | 条件允许 | TC-FEEDBACK-OWNER, TC-FEEDBACK-NONOWNER, TC-FEEDBACK-SUP |
| 反馈处理 | 知识管理员 | 条件允许 | TC-FEEDBACK-OWNER, TC-FEEDBACK-NONOWNER, TC-FEEDBACK-SUP |
| 反馈处理 | 管理层 | 条件允许 | TC-FEEDBACK-OWNER, TC-FEEDBACK-NONOWNER, TC-FEEDBACK-SUP |
| 团队待办查看 | 前台 | 拒绝 | TC-TEAMVIEW-FRONT |
| 团队待办查看 | 运营专员 | 拒绝 | TC-TEAMVIEW-SPEC |
| 团队待办查看 | 会员经理 | 拒绝 | TC-TEAMVIEW-MEMBER |
| 团队待办查看 | 商机经理 | 拒绝 | TC-TEAMVIEW-OPP |
| 团队待办查看 | 招商顾问 | 拒绝 | TC-TEAMVIEW-ADVISOR |
| 团队待办查看 | 运营主管 | 允许 | TC-TEAMVIEW-SUP |
| 团队待办查看 | 知识管理员 | 拒绝 | TC-TEAMVIEW-ADMIN |
| 团队待办查看 | 管理层 | 拒绝 | TC-TEAMVIEW-MGMT |

用例总数：72 条（角色型 48 条，待办上下文 18 条，手动发起 3 条，反馈处理 3 条）。

矩阵表由 `src/sop_permissions/matrix.py` 的 `render_matrix_markdown()` 生成，
与 `evidence/snapshots/matrix.md` 是同一份输出；测试 `tests/test_ac2_matrix.py`
核对 README 里的矩阵表与渲染输出逐字一致、每格都有对应测试用例、
每条用例都出现在映射里。

## 测试

- `tests/test_ac1_permission_cases.py`：72 条权限用例（AC1 要求 ≥ 30 条），
  角色型 48 条（6 个动作 × 8 个岗位）、待办上下文 18 条（3 个动作 × 6 种上下文）、
  手动发起 3 条、反馈处理 3 条。
- `tests/test_ac2_matrix.py`：矩阵 8 × 11 = 88 格完整性与用例一一对应、README 逐字一致。
- `tests/test_ac3_isolation.py`：跨会所隔离 8 条（AC3）。
- `tests/test_rules_edge.py`：规则边界 9 条。
- `scripts/mutation_check.py`：变异自证。M1 把发布权限放开到全部岗位，
  前台发布用例 TC-PUB-FRONT 必须变红；M2 禁用跨会所隔离过滤，
  会所 A 主管隔离用例必须变红；变异只动临时复制件，本仓文件 SHA 不变。

## 待确认问题（任务原文未明说的两处理解，正式交付前须核心团队确认）

1. 模板草稿编辑的岗位范围：任务原文只明说发布与停用限运营主管与知识管理员，
   未明说草稿编辑限哪些岗位。样品暂按运营专员、运营主管、知识管理员三岗允许，
   其余五岗拒绝。
2. “改派与取消实例（仅主管）”里的“主管”是否只指运营主管，管理层是否也可改派与取消。
   样品暂按仅运营主管。
3. 团队待办查看里，运营主管是否能看到本会所全部待办（含未分派的），还是只看已分派的。
   样品暂按本会所全部待办。

## 依赖与对接点

- 依赖 S2-IAM（身份、角色与数据范围），本样品用接口桩 / mock 先行：
  岗位、会所、业务对象访问权均由 `User` / `Template` / `Instance` / `Todo`
  四个虚构模型表达，未接真实 IAM；正式交付时把 `can()` 的输入换成 S2-IAM 的
  真实角色与数据范围查询，判定规则与用例编号不变。
- 正式交付的测试报告由本样品的 pytest 输出 + Vitest / 真实接口联调补齐；
  样品不含真实业务数据接入、不含平台集成。

## 文件清单

见 `MANIFEST.sha256`（不含 MANIFEST 自身与自测输出日志
`evidence/selftest-setup-sh-20261127.log`，后者写入即改变自身哈希，无法列入清单自证）。
证据日志见 `evidence/`：pytest 日志、变异自证日志、自测日志与两份渲染快照。
