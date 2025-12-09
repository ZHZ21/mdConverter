# PDF 中文乱码修复说明

## 问题描述

生成的 PDF 文件中中文显示为乱码或方块。

## 原因分析

reportlab 默认使用的字体（如 Helvetica）不支持中文字符，导致中文无法正确显示。

## 解决方案

已添加中文字体自动注册功能，程序会自动检测并注册系统中可用的中文字体。

### 支持的字体

程序会按以下顺序尝试注册字体：

#### macOS
1. **PingFang SC** (苹方) - `/System/Library/Fonts/PingFang.ttc`
2. **STHeiti** (华文黑体) - `/System/Library/Fonts/STHeiti Light.ttc`
3. **Arial Unicode MS** - `/Library/Fonts/Arial Unicode.ttf`

#### Windows
1. **SimSun** (宋体) - `C:/Windows/Fonts/simsun.ttc`
2. **SimHei** (黑体) - `C:/Windows/Fonts/simhei.ttf`
3. **Microsoft YaHei** (微软雅黑) - `C:/Windows/Fonts/msyh.ttc`

#### Linux
1. **WQY MicroHei** (文泉驿微米黑) - `/usr/share/fonts/truetype/wqy/wqy-microhei.ttc`
2. **WQY ZenHei** (文泉驿正黑) - `/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc`
3. **AR PL UMing** (文鼎PL中楷) - `/usr/share/fonts/truetype/arphic/uming.ttc`

### 降级方案

如果系统字体都不可用，程序会尝试使用 reportlab 的内置 CID 字体：
- **STSong-Light** (华文宋体)

如果仍然失败，会使用默认字体（可能不支持中文，会显示警告）。

## 使用方法

无需额外配置，程序会自动检测和注册字体。转换时会显示使用的字体信息：

```
✓ 已注册中文字体: PingFangSC (PingFangSC-Regular)
```

## 验证修复

运行以下命令测试：

```bash
# 测试简单文档
python -c "from src.converter import MarkdownConverter; c = MarkdownConverter('tests/test_simple.md'); c.to_pdf('output/test_simple_fixed.pdf')"

# 测试包含表格的文档
python -c "from src.converter import MarkdownConverter; c = MarkdownConverter('tests/test_table.md'); c.to_pdf('output/test_table_fixed.pdf')"

# 测试完整文档
python -c "from src.converter import MarkdownConverter; c = MarkdownConverter('tests/test_pdf_with_image.md'); c.to_pdf('output/test_pdf_with_image_fixed.pdf')"
```

## 技术实现

1. **字体注册**: 使用 `reportlab.pdfbase.ttfonts.TTFont` 注册 TrueType 字体
2. **自动检测**: 按优先级检测系统字体
3. **样式应用**: 在所有文本样式中使用中文字体
4. **表格支持**: 表格中的中文也使用中文字体

## 注意事项

1. **字体文件**: 确保系统中有可用的中文字体文件
2. **权限**: 某些系统字体可能需要读取权限
3. **TTC 文件**: 程序会自动处理 TTC（TrueType Collection）字体文件
4. **性能**: 字体注册只在首次使用时执行，后续使用会复用

## 故障排查

如果仍然出现乱码：

1. **检查字体文件是否存在**:
   ```bash
   # macOS
   ls -la /System/Library/Fonts/PingFang.ttc
   
   # Windows
   dir C:\Windows\Fonts\simsun.ttc
   
   # Linux
   ls -la /usr/share/fonts/truetype/wqy/wqy-microhei.ttc
   ```

2. **查看注册信息**: 运行转换时会显示使用的字体

3. **手动指定字体**: 如果系统字体不可用，可以：
   - 安装中文字体到系统
   - 或修改代码中的字体路径

## 更新日志

- ✅ 添加中文字体自动注册功能
- ✅ 支持 macOS、Windows、Linux 三大平台
- ✅ 支持 TTC 字体文件
- ✅ 表格中文显示修复
- ✅ 添加字体注册信息提示

