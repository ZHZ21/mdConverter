# Markdown 转换工具

将 Markdown (.md) 文件转换为 Word (.docx)、Excel (.xlsx) 和 PDF (.pdf) 格式。

## 项目结构

```
md_converter/
├── src/              # 源代码
├── tests/            # 测试文件
├── docs/             # 文档
├── examples/         # 示例代码
├── scripts/          # 部署脚本
└── output/           # 输出目录
```

详细结构说明请参考 [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)

## 功能特性

- ✅ 支持转换为 DOCX 格式（保留标题、段落、列表、表格、代码块等格式）
- ✅ 支持转换为 XLSX 格式（按行存储，标注内容类型）
- ✅ 支持转换为 PDF 格式（支持表格、图片、代码块等）
- ✅ 支持表格转换
- ✅ 支持图片转换（PDF）
- ✅ 支持代码块转换
- ✅ 支持多级标题、列表、引用等

## 快速开始

### 安装

```bash
pip install -r requirements.txt
```

### 使用方法

#### 命令行使用

```bash
# 转换为所有格式
python main.py tests/test_simple.md

# 只转换为 PDF
python main.py tests/test_simple.md -f pdf

# 指定输出目录
python main.py tests/test_simple.md -o output
```

#### Python 脚本使用

```python
import sys
from pathlib import Path

# 添加 src 目录到路径
sys.path.insert(0, str(Path(__file__).parent / 'src'))

from converter import MarkdownConverter

# 转换为 PDF
converter = MarkdownConverter('tests/test_pdf.md')
converter.to_pdf('output/test.pdf')

# 同时转换为三种格式
converter.convert_all(output_dir='output')
```

#### 运行示例

```bash
# 运行示例代码
python examples/example.py

# 运行测试
python tests/test_pdf_example.py
```

## 依赖包

- markdown >= 3.4.0
- python-docx >= 0.8.11
- openpyxl >= 3.1.0
- beautifulsoup4 >= 4.12.0
- reportlab >= 4.0.0
- Pillow >= 9.0.0

## 测试文件

测试文件位于 `tests/` 目录：

- `test_simple.md` - 简单测试文档
- `test_medium.md` - 中等复杂度文档
- `test_complex.md` - 复杂测试文档
- `test_table.md` - 表格测试文档
- `test_pdf.md` - PDF 转换测试（包含表格）
- `test_pdf_with_image.md` - PDF 转换测试（包含表格和图片）

## 文档

所有文档位于 `docs/` 目录：

- [README.md](docs/README.md) - 详细使用说明
- [PDF功能说明.md](docs/PDF功能说明.md) - PDF 功能详细说明
- [内网环境准备指南.md](docs/内网环境准备指南.md) - 内网部署指南
- [快速部署指南.md](docs/快速部署指南.md) - 快速部署步骤

## 功能说明

### DOCX 转换
- 保留 Markdown 的标题层级、段落、列表、代码块等格式
- 支持表格转换，表头自动加粗
- 使用预定义 Word 样式

### XLSX 转换
- 将内容按行存储
- 第一列标注内容类型（标题、段落、列表等）
- 第二列为具体内容
- 标题自动加粗

### PDF 转换
- 支持表格转换（带边框和样式）
- 支持图片转换（自动调整大小）
- 支持代码块（等宽字体）
- 支持多级标题、列表、引用等
- A4 页面格式，2cm 边距

## 图片支持

PDF 转换支持图片，图片路径可以是：
- 相对路径：`![描述](images/test.png)`（相对于 Markdown 文件）
- 绝对路径：`![描述](/path/to/image.jpg)`

支持的图片格式：PNG, JPG, JPEG, GIF 等（Pillow 支持的格式）

## 内网部署

本项目支持内网环境部署，详细说明请参考：
- `docs/内网环境准备指南.md` - 详细部署指南
- `docs/快速部署指南.md` - 快速部署步骤
- `docs/部署检查清单.md` - 部署检查清单

## 注意事项

1. **文件编码**: 所有 Markdown 文件应使用 UTF-8 编码
2. **图片路径**: PDF 转换时，确保图片路径正确且文件存在
3. **大文件**: 大文件转换可能需要较长时间
4. **特殊格式**: 某些特殊 Markdown 格式可能无法完全保留

## 常见问题

**Q: 如何导入 converter 模块？**
A: 需要将 `src/` 目录添加到 Python 路径：
```python
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'src'))
from converter import MarkdownConverter
```

**Q: PDF 转换失败？**
A: 确保已安装 reportlab 和 Pillow，检查图片路径是否正确。

**Q: 图片不显示？**
A: 检查图片路径是否正确，确保使用相对路径或绝对路径，图片文件必须存在。

## 许可证

本项目仅供学习和参考使用。
