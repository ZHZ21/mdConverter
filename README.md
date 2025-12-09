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

详细结构说明请参考 [docs/PROJECT_STRUCTURE.md](docs/PROJECT_STRUCTURE.md)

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
```

#### 运行示例

```bash
# 运行示例代码
python examples/example.py

# 运行测试
python tests/test_pdf_example.py

# 测试中文字体支持
python tests/test_chinese_font.py
```

## 功能特性

- ✅ DOCX 转换（保留格式、表格、代码块）
- ✅ XLSX 转换（按行存储，标注类型）
- ✅ PDF 转换（支持表格、图片、代码块）
- ✅ **中文字体支持**（自动检测并注册系统字体，解决乱码问题）
- ✅ 表格转换
- ✅ 图片转换（PDF）
- ✅ 代码块转换

## 文档

所有文档位于 `docs/` 目录：

- [详细使用说明](docs/README_详细说明.md)
- [项目结构说明](docs/PROJECT_STRUCTURE.md)
- [PDF功能说明](docs/PDF功能说明.md)
- [PDF中文乱码修复说明](docs/PDF中文乱码修复说明.md)
- [内网部署指南](docs/内网环境准备指南.md)

## 依赖包

- markdown >= 3.4.0
- python-docx >= 0.8.11
- openpyxl >= 3.1.0
- beautifulsoup4 >= 4.12.0
- reportlab >= 4.0.0
- Pillow >= 9.0.0

## 常见问题

**Q: 如何导入 converter 模块？**
A: 需要将 `src/` 目录添加到 Python 路径：
```python
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'src'))
from converter import MarkdownConverter
```

**Q: PDF 中中文显示为乱码？**
A: ✅ **已修复！** 程序会自动检测并注册系统中文字体。支持的字体包括：
- macOS: PingFang SC, STHeiti
- Windows: SimSun, SimHei, Microsoft YaHei
- Linux: WQY MicroHei, WQY ZenHei

如果仍有问题，请参考 [PDF中文乱码修复说明](docs/PDF中文乱码修复说明.md)

**Q: PDF 转换失败？**
A: 确保已安装 reportlab 和 Pillow，检查图片路径是否正确。

**Q: 图片不显示？**
A: 检查图片路径是否正确，确保使用相对路径或绝对路径，图片文件必须存在。

## 更新日志

### v1.1.0
- ✅ 修复 PDF 中文乱码问题
- ✅ 添加中文字体自动注册功能
- ✅ 支持 macOS、Windows、Linux 三大平台
- ✅ 优化表格中文显示

### v1.0.0
- ✅ 支持 DOCX、XLSX、PDF 转换
- ✅ 支持表格、图片、代码块
- ✅ 项目结构重构

## 许可证

本项目仅供学习和参考使用。
