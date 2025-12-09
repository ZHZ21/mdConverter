@echo off
REM 内网离线安装脚本
REM 使用方法: install_offline.bat

setlocal

set PACKAGE_DIR=packages
set REQUIREMENTS=requirements.txt

echo ==========================================
echo Markdown 转换工具 - 离线安装脚本
echo ==========================================
echo.

REM 检查 packages 目录是否存在
if not exist "%PACKAGE_DIR%" (
    echo 错误: 找不到 %PACKAGE_DIR% 目录
    echo 请确保已将依赖包下载到 %PACKAGE_DIR% 目录
    exit /b 1
)

REM 检查 requirements.txt 是否存在
if not exist "%REQUIREMENTS%" (
    echo 错误: 找不到 %REQUIREMENTS% 文件
    exit /b 1
)

REM 检查 pip 是否可用
where pip >nul 2>&1
if errorlevel 1 (
    echo 错误: 找不到 pip 命令，请先安装 pip
    exit /b 1
)

echo 开始安装依赖包...
echo.

REM 离线安装所有依赖包
pip install --no-index --find-links %PACKAGE_DIR% -r %REQUIREMENTS%

if errorlevel 1 (
    echo.
    echo 错误: 安装失败，请检查错误信息
    exit /b 1
)

echo.
echo ==========================================
echo 安装完成！
echo ==========================================
echo.
echo 正在验证安装...
python -c "from converter import MarkdownConverter; print('✓ 验证成功！所有依赖包已正确安装')" 2>nul

if errorlevel 1 (
    echo.
    echo 警告: 验证失败，请检查安装日志
) else (
    echo.
    echo 可以开始使用转换工具了！
    echo 运行示例: python converter.py example.md
)

echo.
pause

