"""
创建测试图片
"""
import sys
from pathlib import Path

# 添加项目根目录到路径
project_root = Path(__file__).parent.parent
images_dir = project_root / 'tests' / 'images'
images_dir.mkdir(parents=True, exist_ok=True)

try:
    from PIL import Image, ImageDraw, ImageFont
    
    # 创建一个简单的测试图片
    img = Image.new('RGB', (400, 200), color='white')
    draw = ImageDraw.Draw(img)
    
    # 绘制文本
    text = "Test Image\nMarkdown to PDF"
    draw.text((50, 50), text, fill='black')
    
    # 绘制一个矩形
    draw.rectangle([50, 100, 350, 150], outline='blue', width=3)
    
    # 保存图片
    img_path = images_dir / 'test_image.png'
    img.save(str(img_path))
    print(f"✓ 测试图片已创建: {img_path}")
    
except ImportError:
    print("Pillow 未安装，跳过图片创建")
    print("可以使用其他图片文件进行测试")

