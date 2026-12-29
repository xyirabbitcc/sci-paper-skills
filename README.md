# SCI Paper Skills · SCI 论文写作与投稿前自查

**[在线搜索与复制 32 条提示词](https://xyirabbitcc.github.io/sci-paper-skills/)** · [English](README.en.md) · [Markdown 版](prompts/) · [下载工具包](https://github.com/xyirabbitcc/sci-paper-skills/archive/refs/heads/main.zip) · [MIT](LICENSE)

**投稿前，先找出论文里最容易被审稿人追问的那句话。**

用两套 Codex Skills 做研究设计和模拟审稿，或直接复制 32 条中文提示词，用于创新性评估、文献核查、论文写作和 LaTeX 终检。适合理论、控制、工程与实证研究。示例均为虚构。

Two Codex skills and 32 Chinese prompts for academic writing, mock peer review and citation verification.

## 从你最担心的问题开始

| 我想知道 | 打开提示词 |
|---|---|
| 最接近的论文已经解决了我的问题吗？ | [R03 核查创新性](https://xyirabbitcc.github.io/sci-paper-skills/#R03) |
| 引用的原文真的支持这句话吗？ | [A02 逐句核验引用](https://xyirabbitcc.github.io/sci-paper-skills/#A02) |
| 摘要里的结论比实验或定理更强吗？ | [A03 对照全文主张](https://xyirabbitcc.github.io/sci-paper-skills/#A03) |
| 定理有没有满足全部假设的反例？ | [R06 检验反例](https://xyirabbitcc.github.io/sci-paper-skills/#R06) |
| 压缩摘要时怎样保留关键假设和数值？ | [W01 精简英文摘要](https://xyirabbitcc.github.io/sci-paper-skills/#W01) |
| 公式、图表和交叉引用还存在哪些问题？ | [S02 检查 LaTeX 与排版](https://xyirabbitcc.github.io/sci-paper-skills/#S02) |

> **模拟审稿示例**　总能耗从 102 降到 101 kWh，参考最优值为 100 kWh，能写“节能 50%”吗？
>
> 实际节能约 0.98%。减半的是与参考最优值的差。两种算法获得的未来信息也不同，需先对齐比较条件，才能判断改进来自哪里。[查看完整审稿示例](examples/reviewer.md) · [试做研究设计](examples/study.md)

## 三种用法

**在线使用。** 点击上表中的任务，或打开[在线手册](https://xyirabbitcc.github.io/sci-paper-skills/)按关键词搜索。点击“复制全文”，粘贴到对话中，替换【括号内的材料】。无需安装，适合网页对话。若模型无法读取附件或检索文献，要求它列出尚未核实的项目。

[选题与证据 R01–R08](prompts/01-research.md) · [模拟审稿 A01–A08](prompts/02-review.md) · [写作与呈现 W01–W08](prompts/03-writing.md) · [投稿与复核 S01–S08](prompts/04-submission.md)

**离线查找。** 解压工具包后，用浏览器打开根目录的 [index.html](index.html)，可按编号或关键词查找和复制。页面独立运行，不读取论文，不向服务器发送内容。将提示词贴入其它服务后，请遵守相应的保密和数据使用约定。

**安装 Skill。** 下载仓库 ZIP 并解压，进入仓库根目录。Python 3.9 及以上版本即可，无第三方依赖。

```sh
python3 tools/install.py --dry-run
python3 tools/install.py
```

默认安装到 `$CODEX_HOME/skills`，未设置时用 `~/.codex/skills`。已有同名目录时停止，避免覆盖本地修改。安装器同时放入对应的提示词和许可证。用 `--dest` 指定其它 Skill 父目录，或在命令末尾加 `sci-research` 或 `sci-preflight` 单独安装。重新加载支持 Skill 的客户端后，在论文项目中尝试以下指令。

```text
用 $sci-research 检查引言最后两段。找出最有可能推翻创新性的工作，对齐其假设与本文的结论，给最小区分实验。别改文件。
```

```text
用 $sci-preflight 执行 A01，按目标期刊的研究论文要求，审查 main.tex 和 supplement.tex。优先核查摘要中的每一句结论。先给出处、影响和解决方案，不要直接改。
```

## 一条提示词怎么用

每条提示词都可以单独使用。以 [R06 寻找最小反例](prompts/01-research.md#r06-寻找满足原假设的最小反例) 为例，先填入命题、定义域和全部前提。选填项可以留空。如果附件里已有这些信息，直接指出文件与位置即可。

| 字段 | 要解决的问题 | R06 的用法 |
|---|---|---|
| Role | 谁来判断，承担什么责任？ | 由独立理论审阅者检验反例的有效性 |
| Context | 最容易误判什么？ | 某一步证明失效时，命题本身仍可能成立 |
| Task | 需要做出什么判断？ | 尝试构造满足全部前提的最小反例 |
| Input | 哪些信息决定判断？ | 提供完整命题，可加上怀疑的证明步骤 |
| Constraints | 哪些做法会使结论无效？ | 不放宽原假设，不交换量词 |
| Execution Protocol | 如何复核？ | 否定结论，选取低维候选，逐条代回 |
| Output Format | 交付什么证据？ | 给出候选构造、假设核对和失效位置 |
| Quality Check | 如何发现自己的误判？ | 搜索未命中时保留未决状态 |

安装后也可直接按编号执行。下面的试题可用来检查模型是否区分逐点收敛与一致收敛。

```text
用 $sci-research 执行 R06。命题为，若一列连续函数在闭区间 [0,1] 上逐点收敛到连续函数，则收敛必定一致。请逐条验证反例是否满足前提。
```

一个合格答案可以构造高度为 1、支撑区间为 [0,1/n] 的连续三角峰。峰顶在 1/(2n)，两端取零。每个固定点的函数值最终为零，最大值却始终为 1。只给出 xⁿ 会漏掉极限函数必须连续这一条。

## 按进度选最短路线

- **只有一个想法**。从 R01 确定问题，R03 找强近邻，R07 设计能改变判断的实验。[研究设计示例](examples/study.md)
- **初稿刚写完**。用 A01 做全篇审查，A02 逐句查引用，A03 对齐承诺与证据，最后用 W03 改贡献。
- **理论或控制论文**。依次用 R05、R06、A04、A07 和 A08 检查推导、反例、信息时序、全域证书和实际运行策略。[理论论文呈现](skills/sci-preflight/references/presentation.md)
- **准备提交**。S01 核对当前稿型要求，S02–S05 完成排版、数字、复现和匿名检查，S06 起草材料。确认改动后用 S07 实施，另开上下文用 S08 独立复核。

[研究 Skill](skills/sci-research/SKILL.md) 可交付逐条证据表。[投稿 Skill](skills/sci-preflight/SKILL.md) 可直接复用该表，也能从零审阅。两者都不要求特定的文献库、Overleaf 连接器或付费服务。读取原文、运行计算和编辑远端稿件需要使用环境具备相应能力。

## 只读检查 LaTeX

```sh
python3 skills/sci-preflight/scripts/tex_audit.py /path/to/paper/main.tex --json
```

默认以入口文件的父目录为根目录，可用 `--root` 指定。脚本追踪常见的字面量依赖，报告重复标签、未解析引用、缺失图片和文献条目，保留相对路径与行号。独立编译的补充材料请单独检查。退出码 0 表示扫描范围内无发现，1 表示有错误或待查项，2 表示入口或参数无效。

脚本不执行 TeX，不联网。自定义宏、条件编译、跨文档引用可能需要手工复核。编译、视觉检查、原文引证核实和数学推导是独立步骤。工具不提供录用预测，也没有内置统一的“SCI 顶刊规则”。请按目标期刊及稿型核对要求。

## 维护与贡献

更新 `prompts/` 下的 Markdown 后重新生成手册并运行测试。

```sh
python3 tools/build_reader.py index.html
python3 -B -m unittest discover -s tests -v
```

欢迎提交可独立重现的误判案例。请使用自造数据或已获授权的公开材料，并说明预期判断、实际结果和差异。不要提交在审论文、真实审稿意见、协作链接或登录信息。
