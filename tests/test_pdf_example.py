"""
PDF 转换测试示例
"""

import sys
from pathlib import Path

# 添加项目根目录到路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root / 'src'))

from converter import MarkdownConverter
import os

# 确保输出目录存在
output_dir = project_root / 'output'
os.makedirs(output_dir, exist_ok=True)

print("=" * 60)
print("PDF 转换测试")
print("=" * 60)
print()

# 测试 1: 基本 PDF 转换（包含表格）
print("测试 1: 转换包含表格的文档为 PDF")
print("-" * 60)
try:
    converter = MarkdownConverter(str(project_root / 'tests' / 'test_pdf.md'))
    pdf_file = converter.to_pdf(str(output_dir / 'test_pdf.pdf'))
    print(f"✓ 已生成: {pdf_file}")
except Exception as e:
    print(f"✗ 转换失败: {e}")
print()

# 测试 2: 包含图片的 PDF 转换
print("测试 2: 转换包含图片的文档为 PDF")
print("-" * 60)
try:
    converter = MarkdownConverter(str(project_root / 'tests' / 'test_pdf_with_image.md'))
    pdf_file = converter.to_pdf(str(output_dir / 'test_pdf_with_image.pdf'))
    print(f"✓ 已生成: {pdf_file}")
except Exception as e:
    print(f"✗ 转换失败: {e}")
print()

# 测试 3: 同时转换为所有格式
print("测试 3: 同时转换为 DOCX、XLSX 和 PDF")
print("-" * 60)
try:
    converter = MarkdownConverter(str(project_root / 'tests' / 'test_table.md'))
    docx_path, xlsx_path, pdf_path = converter.convert_all(output_dir=str(output_dir))
    print(f"✓ 已生成 DOCX: {docx_path}")
    print(f"✓ 已生成 XLSX: {xlsx_path}")
    print(f"✓ 已生成 PDF: {pdf_path}")
except Exception as e:
    print(f"✗ 转换失败: {e}")
print()

print("=" * 60)
print("所有测试完成！")
print("=" * 60)
print()
print(f"生成的文件位于 {output_dir} 目录：")
print("- test_pdf.pdf")
print("- test_pdf_with_image.pdf")
print("- test_table.pdf (如果测试3成功)")
print()
print("请打开 PDF 文件查看转换结果！")

