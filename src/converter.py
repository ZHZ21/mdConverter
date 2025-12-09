"""
Markdown 转换工具
支持将 .md 文件转换为 .docx、.xlsx 和 .pdf 格式
"""

import os
import re
from pathlib import Path
from typing import Optional
from urllib.parse import urlparse

try:
    import markdown
    from docx import Document
    from docx.shared import Pt, RGBColor
    from openpyxl import Workbook
    from openpyxl.styles import Font, Alignment
    from bs4 import BeautifulSoup
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import cm
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image as RLImage, PageBreak
    from reportlab.lib import colors
    from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from PIL import Image as PILImage
except ImportError as e:
    print(f"缺少依赖包，请运行: pip install -r requirements.txt")
    raise e


class MarkdownConverter:
    """Markdown 文件转换器"""
    
    # 中文字体名称（类变量，只注册一次）
    _chinese_font_name = None
    _font_registered = False
    
    @classmethod
    def _register_chinese_font(cls):
        """注册中文字体"""
        if cls._font_registered:
            return cls._chinese_font_name
        
        # 尝试注册常见的中文字体
        font_candidates = [
            # macOS 字体
            ('/System/Library/Fonts/PingFang.ttc', 'PingFangSC-Regular', 'PingFangSC'),
            ('/System/Library/Fonts/STHeiti Light.ttc', 'STHeiti', 'STHeiti'),
            ('/Library/Fonts/Arial Unicode.ttf', 'ArialUnicodeMS', 'ArialUnicodeMS'),
            # Windows 字体
            ('C:/Windows/Fonts/simsun.ttc', 'SimSun', 'SimSun'),
            ('C:/Windows/Fonts/simhei.ttf', 'SimHei', 'SimHei'),
            ('C:/Windows/Fonts/msyh.ttc', 'MicrosoftYaHei', 'MicrosoftYaHei'),
            # Linux 字体
            ('/usr/share/fonts/truetype/wqy/wqy-microhei.ttc', 'WQY-MicroHei', 'WQY-MicroHei'),
            ('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc', 'WQY-ZenHei', 'WQY-ZenHei'),
            ('/usr/share/fonts/truetype/arphic/uming.ttc', 'ARPLUMing', 'ARPLUMing'),
        ]
        
        # 尝试注册字体
        for font_path, font_name, display_name in font_candidates:
            font_file = Path(font_path)
            if font_file.exists():
                try:
                    # TTC 文件需要指定字体索引（通常是 0）
                    if font_file.suffix.lower() == '.ttc':
                        # 对于 TTC 文件，尝试不同的索引
                        for index in [0, 1, 2]:
                            try:
                                pdfmetrics.registerFont(TTFont(font_name, str(font_file), subfontIndex=index))
                                cls._chinese_font_name = font_name
                                cls._font_registered = True
                                print(f"✓ 已注册中文字体: {display_name} ({font_name})")
                                return font_name
                            except:
                                continue
                    else:
                        pdfmetrics.registerFont(TTFont(font_name, str(font_file)))
                        cls._chinese_font_name = font_name
                        cls._font_registered = True
                        print(f"✓ 已注册中文字体: {display_name} ({font_name})")
                        return font_name
                except Exception as e:
                    continue
        
        # 如果没有找到系统字体，尝试使用 reportlab 的内置字体
        # 或者使用 NotoSansCJK（如果安装了）
        try:
            # 尝试使用 Noto Sans CJK（如果通过 pip 安装）
            from reportlab.pdfbase.cidfonts import UnicodeCIDFont
            pdfmetrics.registerFont(UnicodeCIDFont('STSong-Light'))
            cls._chinese_font_name = 'STSong-Light'
            cls._font_registered = True
            return 'STSong-Light'
        except:
            pass
        
        # 如果都失败了，使用默认字体（可能不支持中文）
        cls._chinese_font_name = 'Helvetica'
        cls._font_registered = True
        return 'Helvetica'
    
    def __init__(self, input_file: str):
        """
        初始化转换器
        
        Args:
            input_file: 输入的 .md 文件路径
        """
        self.input_file = Path(input_file)
        if not self.input_file.exists():
            raise FileNotFoundError(f"文件不存在: {input_file}")
        
        with open(self.input_file, 'r', encoding='utf-8') as f:
            self.content = f.read()
        
        # 注册中文字体
        self._register_chinese_font()
    
    def to_docx(self, output_file: Optional[str] = None) -> str:
        """
        转换为 .docx 格式
        
        Args:
            output_file: 输出文件路径，默认为输入文件名改后缀
            
        Returns:
            输出文件路径
        """
        if output_file is None:
            output_file = self.input_file.with_suffix('.docx')
        
        # 将 markdown 转换为 HTML
        html = markdown.markdown(self.content, extensions=['extra', 'codehilite', 'tables'])
        soup = BeautifulSoup(html, 'html.parser')
        
        # 创建 Word 文档
        doc = Document()
        
        # 按顺序处理所有元素（保持文档结构）
        for element in soup.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'p', 'ul', 'ol', 'code', 'pre', 'table']):
            if element.name.startswith('h'):
                # 标题
                level = int(element.name[1])
                heading = doc.add_heading(element.get_text(), level=level)
            elif element.name == 'p':
                # 段落
                text = element.get_text()
                if text.strip():  # 只添加非空段落
                    doc.add_paragraph(text)
            elif element.name in ['ul', 'ol']:
                # 列表
                for li in element.find_all('li'):
                    doc.add_paragraph(li.get_text(), style='List Bullet' if element.name == 'ul' else 'List Number')
            elif element.name in ['code', 'pre']:
                # 代码块
                p = doc.add_paragraph(element.get_text())
                p.style = 'No Spacing'
                for run in p.runs:
                    run.font.name = 'Courier New'
                    run.font.size = Pt(10)
            elif element.name == 'table':
                # 表格
                rows = element.find_all('tr')
                if not rows:
                    continue
                
                # 确定列数（取第一行的列数）
                first_row = rows[0]
                cols = len(first_row.find_all(['th', 'td']))
                if cols == 0:
                    continue
                
                # 创建 Word 表格
                table = doc.add_table(rows=len(rows), cols=cols)
                table.style = 'Light Grid Accent 1'  # 使用预定义表格样式
                
                # 填充表格数据
                for row_idx, html_row in enumerate(rows):
                    cells = html_row.find_all(['th', 'td'])
                    for col_idx, html_cell in enumerate(cells):
                        if col_idx < cols:
                            cell = table.rows[row_idx].cells[col_idx]
                            cell.text = html_cell.get_text().strip()
                            
                            # 如果是表头（th），加粗
                            if html_cell.name == 'th':
                                for paragraph in cell.paragraphs:
                                    for run in paragraph.runs:
                                        run.font.bold = True
        
        doc.save(output_file)
        return str(output_file)
    
    def to_xlsx(self, output_file: Optional[str] = None) -> str:
        """
        转换为 .xlsx 格式（按行存储内容）
        
        Args:
            output_file: 输出文件路径，默认为输入文件名改后缀
            
        Returns:
            输出文件路径
        """
        if output_file is None:
            output_file = self.input_file.with_suffix('.xlsx')
        
        wb = Workbook()
        ws = wb.active
        ws.title = "Markdown Content"
        
        # 设置列宽
        ws.column_dimensions['A'].width = 15
        ws.column_dimensions['B'].width = 80
        
        # 添加标题行
        ws['A1'] = '类型'
        ws['B1'] = '内容'
        ws['A1'].font = Font(bold=True, size=12)
        ws['B1'].font = Font(bold=True, size=12)
        
        row = 2
        lines = self.content.split('\n')
        
        for line in lines:
            if not line.strip():
                continue
            
            # 检测内容类型
            content_type = "普通文本"
            if line.startswith('#'):
                level = len(re.match(r'^#+', line).group())
                content_type = f"标题{level}"
                line = line.lstrip('#').strip()
            elif line.startswith('-') or line.startswith('*'):
                content_type = "列表项"
                line = line.lstrip('-*').strip()
            elif line.startswith('```'):
                content_type = "代码块"
            
            ws[f'A{row}'] = content_type
            ws[f'B{row}'] = line
            ws[f'A{row}'].alignment = Alignment(vertical='top')
            ws[f'B{row}'].alignment = Alignment(wrap_text=True, vertical='top')
            
            # 标题加粗
            if content_type.startswith("标题"):
                ws[f'B{row}'].font = Font(bold=True, size=11)
            
            row += 1
        
        wb.save(output_file)
        return str(output_file)
    
    def to_pdf(self, output_file: Optional[str] = None) -> str:
        """
        转换为 .pdf 格式
        
        Args:
            output_file: 输出文件路径，默认为输入文件名改后缀
            
        Returns:
            输出文件路径
        """
        if output_file is None:
            output_file = self.input_file.with_suffix('.pdf')
        
        # 将 markdown 转换为 HTML
        html_content = markdown.markdown(
            self.content, 
            extensions=['extra', 'codehilite', 'tables', 'fenced_code']
        )
        soup = BeautifulSoup(html_content, 'html.parser')
        
        # 创建 PDF 文档
        doc = SimpleDocTemplate(
            str(output_file),
            pagesize=A4,
            rightMargin=2*cm,
            leftMargin=2*cm,
            topMargin=2*cm,
            bottomMargin=2*cm
        )
        
        # 获取中文字体名称
        chinese_font = self._chinese_font_name or self._register_chinese_font()
        
        # 定义样式
        styles = getSampleStyleSheet()
        
        # 自定义样式（使用中文字体）
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontName=chinese_font,
            fontSize=24,
            textColor=colors.HexColor('#000000'),
            spaceAfter=12,
            spaceBefore=20,
        )
        
        heading2_style = ParagraphStyle(
            'CustomHeading2',
            parent=styles['Heading2'],
            fontName=chinese_font,
            fontSize=18,
            textColor=colors.HexColor('#000000'),
            spaceAfter=10,
            spaceBefore=15,
        )
        
        heading3_style = ParagraphStyle(
            'CustomHeading3',
            parent=styles['Heading3'],
            fontName=chinese_font,
            fontSize=14,
            textColor=colors.HexColor('#000000'),
            spaceAfter=8,
            spaceBefore=12,
        )
        
        code_style = ParagraphStyle(
            'CodeStyle',
            parent=styles['Normal'],
            fontName='Courier',  # 代码使用等宽字体
            fontSize=9,
            leftIndent=20,
            rightIndent=20,
            backColor=colors.HexColor('#f4f4f4'),
            borderColor=colors.HexColor('#dddddd'),
            borderWidth=1,
            borderPadding=5,
        )
        
        normal_style = ParagraphStyle(
            'Normal',
            parent=styles['Normal'],
            fontName=chinese_font,  # 正文使用中文字体
            fontSize=12,
            leading=18,
            spaceAfter=6,
        )
        
        # 构建内容
        story = []
        base_path = self.input_file.parent.absolute()
        
        # 处理所有元素
        for element in soup.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'p', 'ul', 'ol', 'table', 'pre', 'code', 'blockquote', 'img']):
            if element.name.startswith('h'):
                level = int(element.name[1])
                text = element.get_text().strip()
                if text:
                    if level == 1:
                        story.append(Paragraph(text, title_style))
                    elif level == 2:
                        story.append(Paragraph(text, heading2_style))
                    else:
                        story.append(Paragraph(text, heading3_style))
                    story.append(Spacer(1, 6))
            
            elif element.name == 'p':
                text = element.get_text().strip()
                if text:
                    # 处理粗体、斜体等格式
                    text = self._format_text_for_reportlab(text, element)
                    story.append(Paragraph(text, normal_style))
                    story.append(Spacer(1, 6))
            
            elif element.name in ['ul', 'ol']:
                for li in element.find_all('li'):
                    text = li.get_text().strip()
                    if text:
                        prefix = "• " if element.name == 'ul' else ""
                        text = self._format_text_for_reportlab(prefix + text, li)
                        story.append(Paragraph(text, normal_style))
                story.append(Spacer(1, 6))
            
            elif element.name == 'table':
                # 处理表格
                table_data = []
                rows = element.find_all('tr')
                for row in rows:
                    cells = row.find_all(['th', 'td'])
                    row_data = [cell.get_text().strip() for cell in cells]
                    table_data.append(row_data)
                
                if table_data:
                    # 创建表格
                    table = Table(table_data)
                    # 获取中文字体名称（用于表格）
                    chinese_font = self._chinese_font_name or self._register_chinese_font()
                    
                    table.setStyle(TableStyle([
                        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#f2f2f2')),
                        ('TEXTCOLOR', (0, 0), (-1, 0), colors.HexColor('#000000')),
                        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                        ('FONTNAME', (0, 0), (-1, 0), chinese_font),  # 表头使用中文字体
                        ('FONTSIZE', (0, 0), (-1, 0), 11),
                        ('BOTTOMPADDING', (0, 0), (-1, 0), 8),
                        ('BACKGROUND', (0, 1), (-1, -1), colors.white),
                        ('FONTNAME', (0, 1), (-1, -1), chinese_font),  # 表格内容使用中文字体
                        ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#dddddd')),
                        ('FONTSIZE', (0, 1), (-1, -1), 10),
                        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f9f9f9')]),
                    ]))
                    story.append(table)
                    story.append(Spacer(1, 12))
            
            elif element.name in ['pre', 'code']:
                text = element.get_text().strip()
                if text:
                    story.append(Paragraph(f'<font face="Courier" size="9">{text}</font>', code_style))
                    story.append(Spacer(1, 6))
            
            elif element.name == 'blockquote':
                text = element.get_text().strip()
                if text:
                    story.append(Paragraph(f'<i>{text}</i>', normal_style))
                    story.append(Spacer(1, 6))
            
            elif element.name == 'img':
                src = element.get('src', '')
                if src:
                    # 处理图片路径
                    parsed = urlparse(src)
                    if not parsed.scheme and not parsed.netloc:
                        img_path = base_path / src
                    else:
                        img_path = Path(src)
                    
                    if img_path.exists():
                        try:
                            # 调整图片大小
                            img = PILImage.open(img_path)
                            width, height = img.size
                            max_width = 15 * cm
                            if width > max_width:
                                ratio = max_width / width
                                width = max_width
                                height = height * ratio
                            
                            story.append(RLImage(str(img_path), width=width, height=height))
                            story.append(Spacer(1, 12))
                        except Exception as e:
                            print(f"警告: 无法加载图片 {img_path}: {e}")
        
        # 构建 PDF
        doc.build(story)
        
        return str(output_file)
    
    def _format_text_for_reportlab(self, text: str, element) -> str:
        """将 HTML 格式转换为 ReportLab 格式"""
        # 先转义特殊字符（但保留我们需要的标签）
        # 转义 & 符号（但保留已存在的 HTML 实体）
        text = text.replace('&', '&amp;')
        # 转义 < > 符号
        text = text.replace('<', '&lt;')
        text = text.replace('>', '&gt;')
        
        # 然后处理 Markdown 格式标记
        # 处理粗体 **text** 或 __text__
        text = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', text)
        text = re.sub(r'__(.+?)__', r'<b>\1</b>', text)
        # 处理斜体 *text* 或 _text_
        text = re.sub(r'(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)', r'<i>\1</i>', text)
        text = re.sub(r'(?<!_)_(?!_)(.+?)(?<!_)_(?!_)', r'<i>\1</i>', text)
        # 处理行内代码 `text`
        text = re.sub(r'`(.+?)`', r'<font face="Courier" size="10">\1</font>', text)
        
        return text
    
    def convert_all(self, output_dir: Optional[str] = None):
        """
        同时转换为 .docx、.xlsx 和 .pdf
        
        Args:
            output_dir: 输出目录，默认为输入文件所在目录
        """
        if output_dir:
            output_dir = Path(output_dir)
            output_dir.mkdir(parents=True, exist_ok=True)
            docx_file = output_dir / self.input_file.with_suffix('.docx').name
            xlsx_file = output_dir / self.input_file.with_suffix('.xlsx').name
            pdf_file = output_dir / self.input_file.with_suffix('.pdf').name
        else:
            docx_file = None
            xlsx_file = None
            pdf_file = None
        
        docx_path = self.to_docx(docx_file)
        xlsx_path = self.to_xlsx(xlsx_file)
        pdf_path = self.to_pdf(pdf_file)
        
        return docx_path, xlsx_path, pdf_path


def main():
    """命令行接口示例"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Markdown 文件转换工具')
    parser.add_argument('input', help='输入的 .md 文件路径')
    parser.add_argument('-o', '--output-dir', help='输出目录（可选）')
    parser.add_argument('-f', '--format', choices=['docx', 'xlsx', 'pdf', 'all'], 
                       default='all', help='输出格式（默认: all）')
    
    args = parser.parse_args()
    
    converter = MarkdownConverter(args.input)
    
    if args.format == 'docx':
        output = converter.to_docx()
        print(f"✓ 已生成: {output}")
    elif args.format == 'xlsx':
        output = converter.to_xlsx()
        print(f"✓ 已生成: {output}")
    elif args.format == 'pdf':
        output = converter.to_pdf()
        print(f"✓ 已生成: {output}")
    else:
        docx_path, xlsx_path, pdf_path = converter.convert_all(args.output_dir)
        print(f"✓ 已生成 DOCX: {docx_path}")
        print(f"✓ 已生成 XLSX: {xlsx_path}")
        print(f"✓ 已生成 PDF: {pdf_path}")


if __name__ == '__main__':
    main()
