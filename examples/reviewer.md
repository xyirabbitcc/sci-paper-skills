# 一次可复查的模拟审稿

以下为虚构的工程论文片段。先把“输入”交给模型，再用下方要点验收。无需真实论文或联网。

## 输入

```text
用 $sci-paper-skills 只读审查下面的摘要、命题和实验。指出最可能改变结论的问题，给一个可手算的检验和保守的英文替换句。

Abstract. Our scheduling algorithm cuts energy use by 50% and guarantees uniform second-order accuracy for any number of jobs.
Claim 1. For each fixed number n of jobs, the approximation error satisfies e(n,h) ≤ n h², where h is the scheduling interval in seconds.
Experiment. Five jobs on one machine. The reference optimum is 100 kWh. The baseline uses 102 kWh and our method uses 101 kWh. All schedules met the same deadlines. The baseline sees only released jobs. Our method receives the full arrival sequence beforehand.
```

## 一份合格的回答

**当前摘要的两个核心判断都需要改。** 现有实验能报告这次调度的耗电量。方法本身的节能效果仍需要同条件比较。

| 位置 | 能复查的问题 | 最小修复 |
|---|---|---|
| 摘要第一项 | 总耗电从 102 到 101 kWh，降幅为 1/102，约 0.98%。相对参考最优值的差从 2 降为 1 kWh，才是 50% | 写出基准和分母，先报绝对值 |
| 摘要第二项与 Claim 1 | 已给上界的常数依赖 n。取一个与命题相容的误差函数 e(n,h)=nh²，令 n=j、h=1/j，则 e/h²=j 无界 | 写成固定任务数，或证明与任务数无关的更强界 |
| 实验最后两句 | 两个算法可用的未来信息不同。仅凭一次比较无法把差值归因于调度规则 | 同时匹配信息、时限与计算预算，把预知全序列的结果单列 |

构造的误差函数说明现有命题不足以推出摘要所暗示的统一二阶界。未给出实际算法的误差公式，因而还不能声称已反驳算法本身。摘要中的 “uniform” 还应写清常数允许依赖哪些参数。

可直接采用的表述为

> For a fixed number of jobs, the error bound is quadratic in the scheduling interval. In a five-job example, the schedule computed with advance arrival information consumed 101 kWh, compared with 102 kWh for the online baseline.

## 改后再查

用 S07 授权只改这两句。随后用 S08 检查标题、图注和结论是否仍把 50% 当作总能耗降幅，确保没有把尚未完成的匹配实验写成事实。
