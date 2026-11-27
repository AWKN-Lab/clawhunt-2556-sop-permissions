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
