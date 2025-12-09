# 测试文件说明

本目录包含了用于测试 Markdown 转换功能的示例文件。

## 测试文件列表

### 1. 简单测试文档 (test_simple.md)
- **复杂度**: ⭐ 简单
- **内容**: 基础标题、段落、简单列表
- **用途**: 测试基本转换功能
- **生成文件**:
  - `test_output/test_simple.docx`
  - `test_output/test_simple.xlsx`

### 2. 中等复杂度测试文档 (test_medium.md)
- **复杂度**: ⭐⭐ 中等
- **内容**: 多级标题、文本格式（粗体、斜体）、有序/无序列表、代码块、表格、引用
- **用途**: 测试多种 Markdown 格式的转换
- **生成文件**:
  - `test_output/test_medium.docx`
  - `test_output/test_medium.xlsx`

### 3. 复杂测试文档 (test_complex.md)
- **复杂度**: ⭐⭐⭐ 复杂
- **内容**: 包含所有 Markdown 特性：多级标题、段落、列表、代码块（多种语言）、表格、引用、文本格式、多级嵌套列表
- **用途**: 全面测试转换功能的完整性和准确性
- **生成文件**:
  - `test_output/test_complex.docx`
  - `test_output/test_complex.xlsx`

### 4. 示例文档 (example.md)
- **复杂度**: ⭐ 简单
- **内容**: 基础示例，用于快速测试
- **生成文件**:
  - `test_output/example.docx`
  - `test_output/example.xlsx`

## 文件结构

```
md_converter/
├── test_simple.md          # 简单测试文档
├── test_medium.md          # 中等复杂度测试文档
├── test_complex.md         # 复杂测试文档
├── example.md              # 示例文档
└── test_output/            # 生成的转换文件
    ├── test_simple.docx
    ├── test_simple.xlsx
    ├── test_medium.docx
    ├── test_medium.xlsx
    ├── test_complex.docx
    ├── test_complex.xlsx
    ├── example.docx
    └── example.xlsx
```

## 使用方法

### 查看测试文件

直接打开 `test_output/` 目录中的文件：
- `.docx` 文件可以用 Microsoft Word、WPS、LibreOffice 等打开
- `.xlsx` 文件可以用 Microsoft Excel、WPS、LibreOffice 等打开

### 重新生成测试文件

运行以下命令重新生成所有测试文件：

```bash
python example.py
```

### 单独转换某个文件

```bash
# 转换为 DOCX
python converter.py test_simple.md -f docx

# 转换为 XLSX
python converter.py test_simple.md -f xlsx

# 同时转换为两种格式
python converter.py test_simple.md
```

## 测试建议

1. **基础测试**: 从 `test_simple.md` 开始，验证基本功能
2. **格式测试**: 使用 `test_medium.md` 测试各种格式转换
3. **完整测试**: 使用 `test_complex.md` 进行全面测试
4. **对比验证**: 打开生成的 `.docx` 和 `.xlsx` 文件，对比原始 `.md` 文件，检查转换准确性

## 注意事项

- 所有测试文件使用 UTF-8 编码
- 生成的 `.docx` 文件保留标题层级、段落、列表等格式
- 生成的 `.xlsx` 文件将内容按行存储，第一列为内容类型，第二列为具体内容
- 某些特殊格式（如图片、链接）可能无法完全转换

