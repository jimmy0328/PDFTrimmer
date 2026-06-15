#!/usr/bin/env python3
"""從 PDF 移除指定頁面。

用法：
    python remove_page.py input.pdf 3
    python remove_page.py input.pdf 3 -o output.pdf
    python remove_page.py input.pdf 2 5 7          # 一次移除多頁

頁碼從 1 開始（第 1 頁就是 1）。
"""

import argparse
import sys
from pathlib import Path

from pypdf import PdfReader, PdfWriter


def remove_pages(input_path: Path, pages_to_remove: list[int], output_path: Path) -> int:
    reader = PdfReader(input_path)
    total = len(reader.pages)

    # 檢查頁碼是否在範圍內
    for p in pages_to_remove:
        if p < 1 or p > total:
            raise ValueError(f"頁碼 {p} 超出範圍，這個 PDF 共有 {total} 頁（可輸入 1~{total}）")

    remove_set = set(pages_to_remove)
    writer = PdfWriter()
    for index, page in enumerate(reader.pages, start=1):
        if index not in remove_set:
            writer.add_page(page)

    if len(writer.pages) == 0:
        raise ValueError("移除後就沒有頁面了，請至少保留一頁")

    with open(output_path, "wb") as f:
        writer.write(f)

    return total


def main() -> int:
    parser = argparse.ArgumentParser(
        description="從 PDF 移除指定頁面（頁碼從 1 開始）",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument("input", type=Path, help="來源 PDF 檔案")
    parser.add_argument("pages", type=int, nargs="+", help="要移除的頁碼，可填多個，例如 2 5 7")
    parser.add_argument(
        "-o", "--output", type=Path, default=None,
        help="輸出檔名，預設為 <原檔名>_edited.pdf",
    )
    args = parser.parse_args()

    if not args.input.exists():
        print(f"找不到檔案：{args.input}", file=sys.stderr)
        return 1

    output = args.output or args.input.with_name(f"{args.input.stem}_edited.pdf")

    try:
        total = remove_pages(args.input, args.pages, output)
    except Exception as e:
        print(f"錯誤：{e}", file=sys.stderr)
        return 1

    removed = sorted(set(args.pages))
    print(f"原本 {total} 頁，移除第 {', '.join(map(str, removed))} 頁 → 剩 {total - len(removed)} 頁")
    print(f"已輸出：{output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
