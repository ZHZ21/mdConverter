"""
使用示例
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

# 示例 1: 转换简单文档为 docx
print("=" * 50)
print("示例 1: 转换简单文档为 DOCX")
print("=" * 50)
converter = MarkdownConverter(str(project_root / 'tests' / 'test_simple.md'))
docx_file = converter.to_docx(str(output_dir / 'test_simple.docx'))
print(f"✓ 已生成: {docx_file}\n")

# 示例 2: 转换中等复杂度文档为 xlsx
print("=" * 50)
print("示例 2: 转换中等复杂度文档为 XLSX")
print("=" * 50)
converter = MarkdownConverter(str(project_root / 'tests' / 'test_medium.md'))
xlsx_file = converter.to_xlsx(str(output_dir / 'test_medium.xlsx'))
print(f"✓ 已生成: {xlsx_file}\n")

# 示例 3: 转换文档为 PDF
print("=" * 50)
print("示例 3: 转换文档为 PDF")
print("=" * 50)
converter = MarkdownConverter(str(project_root / 'tests' / 'test_pdf.md'))
pdf_file = converter.to_pdf(str(output_dir / 'test_pdf.pdf'))
print(f"✓ 已生成: {pdf_file}\n")

# 示例 4: 同时转换复杂文档为三种格式
print("=" * 50)
print("示例 4: 同时转换复杂文档为三种格式")
print("=" * 50)
converter = MarkdownConverter(str(project_root / 'tests' / 'test_complex.md'))
docx_path, xlsx_path, pdf_path = converter.convert_all(output_dir=str(output_dir))
print(f"✓ 已生成 DOCX: {docx_path}")
print(f"✓ 已生成 XLSX: {xlsx_path}")
print(f"✓ 已生成 PDF: {pdf_path}\n")

# 示例 5: 转换包含表格和图片的文档为 PDF
print("=" * 50)
print("示例 5: 转换包含表格和图片的文档为 PDF")
print("=" * 50)
converter = MarkdownConverter(str(project_root / 'tests' / 'test_pdf_with_image.md'))
pdf_file = converter.to_pdf(str(output_dir / 'test_pdf_with_image.pdf'))
print(f"✓ 已生成: {pdf_file}\n")

print("=" * 50)
print("所有转换完成！")
print("=" * 50)
print(f"\n生成的文件位于 {output_dir} 目录：")
print("- test_simple.docx")
print("- test_medium.xlsx")
print("- test_pdf.pdf")
print("- test_complex.docx")
print("- test_complex.xlsx")
print("- test_complex.pdf")
print("- test_pdf_with_image.pdf")

