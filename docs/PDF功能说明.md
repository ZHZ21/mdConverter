# PDF 转换功能说明

## 新增功能

已成功添加 Markdown 到 PDF 的转换功能，支持表格、图片等多种元素。

## 功能特性

### ✅ 已实现功能

1. **表格转换**
   - 支持标准 Markdown 表格
   - 自动添加边框和样式
   - 表头自动加粗和背景色
   - 支持多列表格
   - 支持表格对齐

2. **图片转换**
   - 支持相对路径和绝对路径
   - 自动调整图片大小（最大宽度 15cm）
   - 支持 PNG、JPG、JPEG、GIF 等格式
   - 图片不存在时跳过（不报错）

3. **文本格式**
   - 多级标题（H1-H6）
   - 段落文本
   - 粗体、斜体
   - 行内代码
   - 代码块（等宽字体，带背景）

4. **其他元素**
   - 有序和无序列表
   - 引用块
   - 分隔线

## 使用方法

### 基本使用

```python
from converter import MarkdownConverter

# 转换为 PDF
converter = MarkdownConverter('input.md')
converter.to_pdf('output.pdf')
```

### 命令行使用

```bash
# 转换为 PDF
python converter.py input.md -f pdf

# 同时转换为所有格式
python converter.py input.md
```

## 测试文件

### 1. test_pdf.md
- 包含多种表格示例
- 包含代码块
- 包含文本格式示例
- **位置**: `test_output/test_pdf.pdf`

### 2. test_pdf_with_image.md
- 包含表格
- 包含图片引用
- 包含完整文档结构
- **位置**: `test_output/test_pdf_with_image.pdf`

### 3. test_table.md
- 专门用于表格测试
- 包含多种表格类型
- **位置**: `test_output/test_table.pdf`

## 图片使用说明

### 图片路径格式

1. **相对路径**（推荐）
   ```markdown
   ![描述](images/test.png)
   ```
   图片路径相对于 Markdown 文件所在目录

2. **绝对路径**
   ```markdown
   ![描述](/path/to/image.jpg)
   ```

### 图片要求

- 图片文件必须存在
- 支持的格式：PNG, JPG, JPEG, GIF 等（Pillow 支持的格式）
- 图片会自动调整大小以适应页面宽度（最大 15cm）

### 测试图片

项目包含一个测试图片：
- `images/test_image.png` - 自动生成的测试图片

## PDF 样式

- **页面大小**: A4
- **边距**: 2cm（上下左右）
- **字体**: 
  - 正文：Helvetica, 12pt
  - 代码：Courier, 9-10pt
- **标题**:
  - H1: 24pt, 加粗
  - H2: 18pt, 加粗
  - H3: 14pt, 加粗
- **表格**:
  - 边框：1pt，灰色
  - 表头：灰色背景，加粗
  - 行背景：交替白色和浅灰色

## 依赖包

PDF 转换功能需要以下依赖：

```
reportlab>=4.0.0
Pillow>=9.0.0
```

已包含在 `requirements.txt` 中。

## 技术实现

- 使用 **reportlab** 库生成 PDF（纯 Python，无需系统依赖）
- 使用 **BeautifulSoup** 解析 HTML
- 使用 **Pillow** 处理图片

## 运行测试

```bash
# 运行 PDF 测试
python test_pdf_example.py
```

测试会生成以下文件：
- `test_output/test_pdf.pdf`
- `test_output/test_pdf_with_image.pdf`
- `test_output/test_table.pdf`

## 注意事项

1. **图片路径**: 确保图片路径正确，相对路径相对于 Markdown 文件
2. **文件编码**: Markdown 文件必须使用 UTF-8 编码
3. **大文件**: 包含大量图片的文档转换可能需要较长时间
4. **特殊字符**: 某些特殊字符可能需要转义

## 示例输出

生成的 PDF 文件包含：
- ✅ 完整的文档结构
- ✅ 格式化的表格（带边框和样式）
- ✅ 正确显示的图片（如果路径正确）
- ✅ 格式化的代码块
- ✅ 多级标题和列表

## 更新日志

- ✅ 添加 PDF 转换功能
- ✅ 支持表格转换
- ✅ 支持图片转换
- ✅ 支持代码块格式化
- ✅ 创建测试文件和示例

