# Claude Code Starter Template

A project managed with Claude Code following best practices

## 快速開始

1. **先閱讀 CLAUDE.md** - 包含 Claude Code 的必要規則
2. 在開始任何工作前遵循任務前合規檢查清單
3. 在 `src/` 下使用適當的模組結構
4. 每個完成的任務後提交

## 專案結構

```
Claude Code Starter Template/
├── CLAUDE.md              # Claude Code 的必要規則
├── README.md              # 專案文件
├── .gitignore             # Git 忽略模式
├── src/                   # 原始碼（絕不在根目錄放檔案）
│   ├── main.py            # 主要腳本/入口點
│   └── utils.py           # 工具函數
├── tests/                 # 測試檔案
│   └── test_main.py       # 基本測試
├── docs/                  # 文件
└── output/                # 生成的輸出檔案
```

## 開發指南

- **始終先搜尋**再建立新檔案
- **擴充現有**功能而不是重複
- **使用任務代理**進行 >30 秒的操作
- **單一真相來源**用於所有功能
- **語言無關結構** - 適用於 Python、JS、Java 等
- **可擴展** - 從簡單開始，根據需要成長

## 常用命令

```bash
# 執行主要程式
python src/main.py

# 執行測試
python -m pytest tests/

# 安裝依賴（如果有 requirements.txt）
pip install -r requirements.txt
```

## 特色功能

- ✅ GitHub 自動備份 - 每次提交後自動推送
- ✅ 技術債務預防 - 強制先搜尋後建立
- ✅ 任務代理整合 - 長時間操作的最佳實踐
- ✅ 乾淨的架構 - 單一真相來源原則
- ✅ 完整的文件 - CLAUDE.md 提供清晰的指導

## 授權

此專案使用 Claude Code 範本建立

---

**🎯 範本作者：Chang Ho Chien | HC AI 說人話channel | v1.0.0**
📺 教學影片：https://youtu.be/8Q1bRZaHH24
