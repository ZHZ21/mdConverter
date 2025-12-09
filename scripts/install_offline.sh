#!/bin/bash
# 内网离线安装脚本
# 使用方法: bash install_offline.sh

PACKAGE_DIR="packages"
REQUIREMENTS="requirements.txt"

echo "=========================================="
echo "Markdown 转换工具 - 离线安装脚本"
echo "=========================================="
echo ""

# 检查 packages 目录是否存在
if [ ! -d "$PACKAGE_DIR" ]; then
    echo "错误: 找不到 $PACKAGE_DIR 目录"
    echo "请确保已将依赖包下载到 $PACKAGE_DIR 目录"
    exit 1
fi

# 检查 requirements.txt 是否存在
if [ ! -f "$REQUIREMENTS" ]; then
    echo "错误: 找不到 $REQUIREMENTS 文件"
    exit 1
fi

# 检查 pip 是否可用
if ! command -v pip &> /dev/null; then
    echo "错误: 找不到 pip 命令，请先安装 pip"
    exit 1
fi

echo "开始安装依赖包..."
echo ""

# 离线安装所有依赖包
pip install --no-index --find-links $PACKAGE_DIR -r $REQUIREMENTS

if [ $? -eq 0 ]; then
    echo ""
    echo "=========================================="
    echo "安装完成！"
    echo "=========================================="
    echo ""
    echo "正在验证安装..."
    python -c "from converter import MarkdownConverter; print('✓ 验证成功！所有依赖包已正确安装')" 2>/dev/null
    
    if [ $? -eq 0 ]; then
        echo ""
        echo "可以开始使用转换工具了！"
        echo "运行示例: python converter.py example.md"
    else
        echo ""
        echo "警告: 验证失败，请检查安装日志"
    fi
else
    echo ""
    echo "错误: 安装失败，请检查错误信息"
    exit 1
fi

