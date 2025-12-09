# PDF 转换测试文档

这是一个用于测试 Markdown 到 PDF 转换功能的文档，包含表格、图片等多种元素。

## 标题层级测试

### 三级标题

#### 四级标题

## 段落文本

这是第一段文本，用于测试段落转换功能。可以包含**粗体文本**、*斜体文本*和`行内代码`。

这是第二段文本，包含中文和英文内容。This is a paragraph with both Chinese and English content.

## 列表测试

### 无序列表

- 第一项
- 第二项
  - 子项 A
  - 子项 B
- 第三项

### 有序列表

1. 第一步：准备环境
2. 第二步：安装依赖
3. 第三步：运行转换

## 表格测试

### 简单表格

| 姓名 | 年龄 | 城市 | 职位 |
|------|------|------|------|
| 张三 | 25 | 北京 | 工程师 |
| 李四 | 30 | 上海 | 设计师 |
| 王五 | 28 | 广州 | 产品经理 |

### 数据统计表格

| 月份 | 销售额 | 增长率 | 排名 | 备注 |
|------|--------|--------|------|------|
| 1月 | 100万 | - | 3 | 初始阶段 |
| 2月 | 120万 | +20% | 2 | 稳步增长 |
| 3月 | 150万 | +25% | 1 | 快速增长 |
| 4月 | 140万 | -6.7% | 2 | 略有下降 |

### 复杂表格（带对齐）

| 左对齐 | 居中 | 右对齐 |
|:-------|:----:|-------:|
| 文本内容A | 文本内容B | 文本内容C |
| 数据1 | 数据2 | 数据3 |
| 项目X | 项目Y | 项目Z |

## 代码块测试

### Python 代码

```python
def convert_markdown_to_pdf(input_file, output_file):
    """将 Markdown 文件转换为 PDF"""
    from converter import MarkdownConverter
    
    converter = MarkdownConverter(input_file)
    converter.to_pdf(output_file)
    print(f"转换完成: {output_file}")

# 使用示例
convert_markdown_to_pdf('test.md', 'output.pdf')
```

### JavaScript 代码

```javascript
// JavaScript 示例
function greet(name) {
    console.log(`Hello, ${name}!`);
}

const data = {
    name: "测试",
    value: 123
};
```

## 图片测试

### 说明

图片路径可以是相对路径或绝对路径。如果图片文件存在，将会被正确显示在 PDF 中。

**注意**: 请将测试图片放在与 Markdown 文件相同的目录或指定路径下。

示例图片引用格式：
- 相对路径: `![描述](images/test.png)`
- 绝对路径: `![描述](/path/to/image.jpg)`

### 图片示例（需要实际图片文件）

如果项目目录下有图片文件，可以这样引用：

```
![示例图片](images/sample.png)
```

或者使用绝对路径：

```
![示例图片](/Users/lium/Desktop/Learn/md_converter/images/sample.png)
```

## 引用测试

> 这是一段引用文本。
> 可以包含多行内容。
> 用于突出显示重要信息。

## 分隔线

---

## 文本格式测试

- **粗体文本**
- *斜体文本*
- ***粗斜体***
- `行内代码`
- ~~删除线~~

## 链接测试

这是一个[链接示例](https://www.example.com)，用于测试链接转换。

## 总结

本文档包含了以下测试内容：

1. ✅ 多级标题
2. ✅ 段落文本
3. ✅ 有序和无序列表
4. ✅ 表格（简单、复杂、对齐）
5. ✅ 代码块（多种语言）
6. ✅ 图片引用
7. ✅ 引用块
8. ✅ 文本格式（粗体、斜体等）
9. ✅ 链接

所有内容都应该在 PDF 中正确显示。

