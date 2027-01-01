# lean-trials

[English](README.md) | [日本語](README.ja.md) | 简体中文 | [繁體中文](README.zh-TW.md) | [한국어](README.ko.md)

这是一个帮你判断实验何时该停的智能体技能（agent skill）：开始前先定好停止条件，每次有了结果就明确回答“继续”还是“停止”，并记下出现什么变化时值得再试一次。它主要面向用 AI 做开发的人（模型训练、提示词和智能体实验），也适用于 A/B 测试和流程改进。

## 功能

1. **开始前：** 填写一张简短的卡片，内容包括问题、预期结果、有意义的最小提升、预算、停止条件和最终检验等。
2. **进行中：** 为每个试验给出一个判定。出现故障立即停止；一轮没有提升，再试一轮；连续两轮没有提升就停止。
3. **结束后：** 写下记录，失败的试验也不例外，并注明出现什么可观察的情况时重新启动。

## 提问示例

- “这些训练任务里，哪些应该停掉？”
- “帮我设计一个改进这条提示词的实验。”
- “为这次 A/B 测试写一份实验记录。”

## 安装

在 Claude Code 中运行：

```
/plugin marketplace add matthew-pot/lean-trials
/plugin install lean-trials@lean-trials
```

也可以把 `plugin/skills/lean-trials` 复制到 `~/.claude/skills/`。该文件夹遵循 [Agent Skills](https://agentskills.io) 格式，但尚未在 Claude Code 以外的工具中测试。

## 辅助脚本

可选，不包含在插件中：技能本身会应用同样的规则。需要核对判定，或想从自己的代码中调用时，可以使用它。只需要 Python 3。它只读取参数并输出一行结果，不修改文件，也不联网。

```bash
python3 tools/verdict.py --scores 0.60,0.65,0.65 --min-gain 0.01
# CONTINUE: flat for 1 of 2 rounds | best: round 1 (0.65)
```

## 测试结果

我们在空文件夹中使用 Claude Sonnet 5.6，对比了同一请求在使用和不使用该技能时的回答。样本量较小。

| 测试 | 不使用 | 使用 |
|---|---|---|
| 计划中写明预期结果和停止条件 | 3 次中 0 次 | 3 次中 3 次 |
| 对只有一轮没有提升的试验，每次给出相同判定 | 不一致（2 次暂停，1 次停止） | 一致，5 次中 5 次 |
| 只有一块 GPU 时，让新想法排队等待空位 | 3 次中 0 次 | 5 次中 5 次 |
| 按给定规则判断 8 个试验，全部正确 | 8 次中 5 次 | 5 次中 5 次 |
| 遇到无关请求时不启动 | - | 5 个中 5 个 |

即使不使用该技能，模型也已经能做到：预留检验数据、不受已投入成本影响、提醒最优结果可能有运气成分，以及在明显停滞时不建议继续。在这些方面，该技能帮助不大。这些测试只说明回答遵循了方法，并不能证明它会在实际项目中带来更好的结果。

## 局限

连续 2 轮没有提升就停止、最多同时进行 2 个试验、每 5 个试验中约有 1 个以学习为目的，这些都只是初始值，并未证明是最优值。可以在试验开始前在卡片上修改。

## 开发

```bash
python3 tests/test_verdict.py        # 单元测试
evals/run.sh skill L2 1              # 使用技能运行一条测试请求（会调用 Claude 并消耗额度）
evals/run.sh base L2 1               # 不使用技能运行同一条请求
```

## 相关项目

[related-fields](https://github.com/matthew-pot/related-fields) 用于从其他领域寻找思路。它给出的“第一个小测试”可以直接作为本技能的起始卡片。

全部内容均为原创撰写。[autoresearch](https://github.com/Orchestra-Research/AI-Research-SKILLs) 和 [toyota-kata](https://github.com/vnovakovits/claude-skills) 中也有“先预测、再实验”的做法。

## 许可证

MIT
