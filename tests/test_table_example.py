"""
表格转换测试示例
"""

import sys
from pathlib import Path

# 添加项目根目录到路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root / 'src'))

from converter import MarkdownConverter

# 转换包含表格的 Markdown 文件为 DOCX
print("正在转换包含表格的 Markdown 文件...")
converter = MarkdownConverter(str(project_root / 'tests' / 'test_table.md'))
output_dir = project_root / 'output'
output_dir.mkdir(exist_ok=True)
docx_file = converter.to_docx(str(output_dir / 'test_table.docx'))
print(f"✓ 转换完成: {docx_file}")
print("\n生成的文档包含以下表格:")
print("- 简单表格（3列）")
print("- 复杂表格（带对齐，3列）")
print("- 数据表格（4列）")
print("- 多列表格（7列）")
print("- 统计表格（4列）")
print(f"\n请打开 {docx_file} 查看转换结果！")

