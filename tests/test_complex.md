# 复杂测试文档

这是一个包含多种 Markdown 特性的复杂测试文档。

## 项目介绍

本项目用于测试 Markdown 到 Word 和 Excel 的转换功能。

### 主要功能

1. **文档转换**: 支持 .md 到 .docx 的转换
2. **表格转换**: 支持 .md 到 .xlsx 的转换
3. **格式保留**: 尽可能保留原始格式

## 详细说明

### 代码示例

#### Python 示例

```python
from converter import MarkdownConverter

# 创建转换器
converter = MarkdownConverter('input.md')

# 转换为 Word
converter.to_docx('output.docx')

# 转换为 Excel
converter.to_xlsx('output.xlsx')
```

#### JavaScript 示例

```javascript
// 这是一个 JavaScript 示例
const data = {
    name: "测试",
    value: 123
};

console.log(data);
```

### 数据结构

| 字段名 | 类型 | 说明 | 示例 |
|--------|------|------|------|
| id | int | 唯一标识 | 1 |
| name | string | 名称 | "测试" |
| status | boolean | 状态 | true |
| created_at | datetime | 创建时间 | 2024-01-01 |

### 使用步骤

1. 安装依赖包
   ```bash
   pip install -r requirements.txt
   ```

2. 运行转换脚本
   ```bash
   python converter.py input.md
   ```

3. 查看生成的文件

### 注意事项

> **重要提示**: 
> - 确保输入文件编码为 UTF-8
> - 大文件转换可能需要较长时间
> - 某些特殊格式可能无法完全保留

### 功能列表

- [x] 支持标题转换
- [x] 支持段落转换
- [x] 支持列表转换
- [x] 支持代码块转换
- [ ] 支持图片转换（待实现）
- [ ] 支持链接转换（待实现）

### 引用和强调

这是**粗体**，这是*斜体*，这是***粗斜体***。

这是`行内代码`，这是~~删除线~~。

### 分隔线

---

### 多级列表

1. 第一级项目
   - 第二级项目 A
   - 第二级项目 B
     - 第三级项目 1
     - 第三级项目 2
2. 另一个第一级项目
   - 第二级项目 C

### 代码块（无语言标识）

```
这是纯文本代码块
可以包含任意内容
```

## 总结

这个测试文档包含了：
- 多级标题
- 段落文本
- 有序和无序列表
- 代码块
- 表格
- 引用
- 文本格式（粗体、斜体等）

用于全面测试转换功能。

