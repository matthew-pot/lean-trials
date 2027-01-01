# lean-trials

[English](README.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | 繁體中文 | [한국어](README.ko.md)

這是一個幫你判斷實驗何時該停的代理技能（agent skill）：開始前先訂好停止條件，每次有了結果就明確回答「繼續」或「停止」，並記下出現什麼變化時值得再試一次。它主要提供給用 AI 進行開發的人（模型訓練、提示詞與代理實驗），也適用於 A/B 測試和流程改善。

## 功能

1. **開始前：** 填寫一張簡短的卡片，內容包括問題、預期結果、有意義的最小改善幅度、預算、停止條件和最終檢驗等。
2. **進行中：** 為每個試驗給出一個判定。發生故障就立即停止；一輪沒有改善，再試一輪；連續兩輪沒有改善就停止。
3. **結束後：** 寫下紀錄，失敗的試驗也不例外，並註明出現什麼可觀察的情況時重新啟動。

## 提問範例

- 「這些訓練工作裡，哪些應該停掉？」
- 「幫我規劃一個改善這則提示詞的實驗。」
- 「為這次 A/B 測試寫一份實驗紀錄。」

## 安裝

在 Claude Code 中執行：

```
/plugin marketplace add matthew-pot/lean-trials
/plugin install lean-trials@lean-trials
```

也可以把 `plugin/skills/lean-trials` 複製到 `~/.claude/skills/`。這個資料夾遵循 [Agent Skills](https://agentskills.io) 格式，但尚未在 Claude Code 以外的工具中測試。

## 輔助腳本

可選用，不包含在外掛中：技能本身會套用同樣的規則。需要核對判定，或想從自己的程式碼中呼叫時，可以使用它。只需要 Python 3。它只讀取參數並輸出一行結果，不會修改檔案，也不會連線到網路。

```bash
python3 tools/verdict.py --scores 0.60,0.65,0.65 --min-gain 0.01
# CONTINUE: flat for 1 of 2 rounds | best: round 1 (0.65)
```

## 測試結果

我們在空資料夾中使用 Claude Sonnet 5.6，比較同一個請求在使用與不使用這個技能時的回答。樣本數不多。

| 測試 | 不使用 | 使用 |
|---|---|---|
| 計畫中寫明預期結果和停止條件 | 3 次中 0 次 | 3 次中 3 次 |
| 對只有一輪沒有改善的試驗，每次給出相同判定 | 不一致（2 次暫停，1 次停止） | 一致，5 次中 5 次 |
| 只有一張 GPU 時，讓新想法排隊等候空位 | 3 次中 0 次 | 5 次中 5 次 |
| 依照給定規則判斷 8 個試驗，全部正確 | 8 次中 5 次 | 5 次中 5 次 |
| 遇到無關的請求時不啟動 | - | 5 個中 5 個 |

即使不使用這個技能，模型也已經能做到：預留檢驗資料、不受已投入成本影響、提醒最佳結果可能有運氣成分，以及在明顯停滯時不建議繼續。在這些方面，這個技能的幫助不大。這些測試只說明回答遵循了方法，無法證明它會在實際專案中帶來更好的成果。

## 限制

連續 2 輪沒有改善就停止、最多同時進行 2 個試驗、每 5 個試驗中約有 1 個以學習為目的，這些都只是初始值，並未證實是最佳值。可以在試驗開始前於卡片上修改。

## 開發

```bash
python3 tests/test_verdict.py        # 單元測試
evals/run.sh skill L2 1              # 使用技能執行一則測試請求（會呼叫 Claude 並消耗用量額度）
evals/run.sh base L2 1               # 不使用技能執行同一則請求
```

## 相關專案

[related-fields](https://github.com/matthew-pot/related-fields) 用來從其他領域尋找點子。它提出的「第一個小測試」可以直接作為這個技能的起始卡片。

所有內容皆為全新撰寫。[autoresearch](https://github.com/Orchestra-Research/AI-Research-SKILLs) 和 [toyota-kata](https://github.com/vnovakovits/claude-skills) 中也有「先預測、再實驗」的做法。

## 授權條款

MIT
