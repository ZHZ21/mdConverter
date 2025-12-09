"""
测试中文字体支持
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
print("中文字体支持测试")
print("=" * 60)
print()

test_files = [
    ('test_simple.md', '简单文档'),
    ('test_table.md', '表格文档'),
    ('test_pdf.md', 'PDF测试文档'),
    ('test_pdf_with_image.md', '包含图片的文档'),
]

for md_file, description in test_files:
    md_path = project_root / 'tests' / md_file
    if not md_path.exists():
        print(f"⚠ 跳过: {md_file} (文件不存在)")
        continue
    
    print(f"测试: {description} ({md_file})")
    print("-" * 60)
    try:
        converter = MarkdownConverter(str(md_path))
        pdf_path = output_dir / f"{md_path.stem}_chinese_test.pdf"
        converter.to_pdf(str(pdf_path))
        print(f"✓ 成功生成: {pdf_path}")
        print(f"  请打开 PDF 文件检查中文是否正常显示")
    except Exception as e:
        print(f"✗ 失败: {e}")
    print()

print("=" * 60)
print("测试完成！")
print("=" * 60)
print()
print("请打开生成的 PDF 文件，检查中文是否正常显示。")
print("如果仍有乱码，请参考 docs/PDF中文乱码修复说明.md")

