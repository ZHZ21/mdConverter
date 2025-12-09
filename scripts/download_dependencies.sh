#!/bin/bash
# 下载依赖包脚本（用于内网部署准备）
# 使用方法: bash download_dependencies.sh

PACKAGE_DIR="packages"
REQUIREMENTS="requirements.txt"

echo "=========================================="
echo "Markdown 转换工具 - 依赖包下载脚本"
echo "=========================================="
echo ""

# 检查 requirements.txt 是否存在
if [ ! -f "$REQUIREMENTS" ]; then
    echo "错误: 找不到 $REQUIREMENTS 文件"
    exit 1
fi

# 创建下载目录
echo "创建下载目录: $PACKAGE_DIR"
mkdir -p $PACKAGE_DIR

# 检查 pip 是否可用
if ! command -v pip &> /dev/null; then
    echo "错误: 找不到 pip 命令，请先安装 pip"
    exit 1
fi

echo ""
echo "开始下载依赖包..."
echo "这可能需要几分钟时间，请耐心等待..."
echo ""

# 下载所有依赖包
pip download -r $REQUIREMENTS -d $PACKAGE_DIR

if [ $? -eq 0 ]; then
    echo ""
    echo "=========================================="
    echo "下载完成！"
    echo "=========================================="
    echo ""
    echo "依赖包保存在: $PACKAGE_DIR 目录"
    echo ""
    echo "文件统计:"
    ls -lh $PACKAGE_DIR | tail -n +2 | wc -l | xargs echo "  总文件数:"
    du -sh $PACKAGE_DIR | awk '{print "  总大小: " $1}'
    echo ""
    echo "下一步:"
    echo "1. 将 packages 目录打包: tar -czf packages.tar.gz packages/"
    echo "2. 将打包文件传输到内网机器"
    echo "3. 在内网机器上解压并安装:"
    echo "   pip install --no-index --find-links packages -r requirements.txt"
    echo ""
else
    echo ""
    echo "错误: 下载失败，请检查网络连接和 pip 配置"
    exit 1
fi

