#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Markdown 转换工具 - 主入口
"""

import sys
from pathlib import Path

# 添加 src 目录到路径
sys.path.insert(0, str(Path(__file__).parent / 'src'))

from converter import MarkdownConverter


def main():
    """命令行接口"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Markdown 文件转换工具')
    parser.add_argument('input', help='输入的 .md 文件路径')
    parser.add_argument('-o', '--output-dir', help='输出目录（可选）')
    parser.add_argument('-f', '--format', choices=['docx', 'xlsx', 'pdf', 'all'], 
                       default='all', help='输出格式（默认: all）')
    
    args = parser.parse_args()
    
    converter = MarkdownConverter(args.input)
    
    if args.format == 'docx':
        output = converter.to_docx()
        print(f"✓ 已生成: {output}")
    elif args.format == 'xlsx':
        output = converter.to_xlsx()
        print(f"✓ 已生成: {output}")
    elif args.format == 'pdf':
        output = converter.to_pdf()
        print(f"✓ 已生成: {output}")
    else:
        docx_path, xlsx_path, pdf_path = converter.convert_all(args.output_dir)
        print(f"✓ 已生成 DOCX: {docx_path}")
        print(f"✓ 已生成 XLSX: {xlsx_path}")
        print(f"✓ 已生成 PDF: {pdf_path}")


if __name__ == '__main__':
    main()

