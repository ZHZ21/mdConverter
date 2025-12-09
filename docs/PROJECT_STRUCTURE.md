# 项目结构说明

## 目录结构

```
md_converter/
├── src/                        # 源代码目录
│   ├── __init__.py             # 包初始化文件
│   └── converter.py            # 主转换模块
│
├── tests/                      # 测试文件目录
│   ├── images/                 # 测试图片目录
│   │   └── test_image.png     # 测试图片
│   ├── test_*.md               # 测试 Markdown 文件
│   ├── test_*.py               # 测试脚本
│   └── create_test_image.py   # 创建测试图片脚本
│
├── docs/                       # 文档目录
│   ├── README.md              # 项目说明文档
│   ├── PDF功能说明.md         # PDF 功能说明
│   ├── TEST_FILES.md          # 测试文件说明
│   ├── 内网环境准备指南.md     # 内网部署指南
│   ├── 快速部署指南.md         # 快速部署指南
│   ├── 部署检查清单.md         # 部署检查清单
│   └── 内网部署文件清单.md     # 部署文件清单
│
├── examples/                   # 示例代码目录
│   ├── example.py             # 使用示例
│   └── example.md             # 示例 Markdown 文件
│
├── scripts/                    # 脚本目录
│   ├── download_dependencies.sh    # 下载依赖脚本 (Linux/macOS)
│   ├── download_dependencies.bat  # 下载依赖脚本 (Windows)
│   ├── install_offline.sh         # 离线安装脚本 (Linux/macOS)
│   └── install_offline.bat         # 离线安装脚本 (Windows)
│
├── output/                     # 输出目录（转换生成的文件）
│   ├── *.docx                 # Word 文档
│   ├── *.xlsx                 # Excel 文档
│   └── *.pdf                  # PDF 文档
│
├── main.py                     # 主入口文件（命令行工具）
├── requirements.txt            # Python 依赖包列表
└── PROJECT_STRUCTURE.md        # 本文件（项目结构说明）
```

## 目录说明

### src/
包含核心源代码，主要是 `converter.py` 模块，提供 Markdown 转换功能。

### tests/
包含所有测试相关的文件：
- `test_*.md`: 各种测试用的 Markdown 文件
- `test_*.py`: 测试脚本
- `images/`: 测试图片目录

### docs/
包含所有文档：
- 使用说明
- 部署指南
- 功能说明
- 测试文件说明

### examples/
包含使用示例代码和示例文件。

### scripts/
包含部署和安装相关的脚本：
- 依赖包下载脚本
- 离线安装脚本

### output/
转换生成的文件输出目录。

## 使用方式

### 1. 命令行使用

```bash
# 从项目根目录运行
python main.py input.md -f pdf
```

### 2. Python 脚本使用

```python
import sys
from pathlib import Path

# 添加 src 目录到路径
sys.path.insert(0, str(Path(__file__).parent / 'src'))

from converter import MarkdownConverter

converter = MarkdownConverter('input.md')
converter.to_pdf('output.pdf')
```

### 3. 运行示例

```bash
# 运行示例代码
python examples/example.py

# 运行测试
python tests/test_pdf_example.py
```

## 路径说明

### 相对路径
- 所有测试文件中的路径都是相对于项目根目录
- 图片路径在 Markdown 文件中是相对于 Markdown 文件本身

### 绝对路径
- 可以使用绝对路径指定输入和输出文件

## 注意事项

1. **导入模块**: 使用 `converter` 模块时，需要将 `src/` 目录添加到 Python 路径
2. **图片路径**: 测试文件中的图片路径是相对于 Markdown 文件的
3. **输出目录**: 默认输出到 `output/` 目录，可以自定义

## 文件组织原则

- **源代码**: 集中在 `src/` 目录
- **测试文件**: 集中在 `tests/` 目录
- **文档**: 集中在 `docs/` 目录
- **示例**: 集中在 `examples/` 目录
- **脚本**: 集中在 `scripts/` 目录
- **输出**: 集中在 `output/` 目录

这样的结构使得项目更加清晰、易于维护和扩展。

