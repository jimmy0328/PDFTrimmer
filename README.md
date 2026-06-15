# pdf-editor

一個簡單的 PDF 編輯工具，目前支援從 PDF 移除指定頁面。

## 需求

- [uv](https://docs.astral.sh/uv/)（負責管理 Python 環境與套件）

## 安裝

在專案資料夾執行，依照 `uv.lock` 還原環境：

```bash
uv sync
```

## 使用方式

用 `uv run` 執行，會自動使用專案的虛擬環境：

```bash
# 移除第 3 頁
uv run remove_page.py 你的檔案.pdf 3

# 自訂輸出檔名
uv run remove_page.py 你的檔案.pdf 3 -o 結果.pdf

# 一次移除多頁（第 2、5、7 頁）
uv run remove_page.py 你的檔案.pdf 2 5 7
```

### 參數說明

| 參數 | 說明 |
|------|------|
| `input` | 來源 PDF 檔案 |
| `pages` | 要移除的頁碼，可填多個（例如 `2 5 7`） |
| `-o`, `--output` | 輸出檔名，預設為 `<原檔名>_edited.pdf` |

## 重點

- **頁碼從 1 開始**：第 1 頁就輸入 `1`。
- **不會動到原檔**：預設輸出到 `<原檔名>_edited.pdf`，原始 PDF 保持不變。
- **會擋錯**：頁碼超出範圍、檔案不存在、或移除後變成 0 頁時，會回報錯誤而非直接壞掉。

## 範例

```bash
$ uv run remove_page.py sample.pdf 3
原本 10 頁，移除第 3 頁 → 剩 9 頁
已輸出：sample_edited.pdf
```

## 專案結構

```
pdf-editor/
├── pyproject.toml   # 專案設定，dependencies 裡有 pypdf
├── uv.lock          # 鎖定套件版本
├── remove_page.py   # 主程式
└── README.md
```

## 開發

新增套件：

```bash
uv add <套件名>
```
