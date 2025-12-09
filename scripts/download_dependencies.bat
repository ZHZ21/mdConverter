@echo off
REM 下载依赖包脚本（用于内网部署准备）
REM 使用方法: download_dependencies.bat

setlocal

set PACKAGE_DIR=packages
set REQUIREMENTS=requirements.txt

echo ==========================================
echo Markdown 转换工具 - 依赖包下载脚本
echo ==========================================
echo.

REM 检查 requirements.txt 是否存在
if not exist "%REQUIREMENTS%" (
    echo 错误: 找不到 %REQUIREMENTS% 文件
    exit /b 1
)

REM 创建下载目录
echo 创建下载目录: %PACKAGE_DIR%
if not exist "%PACKAGE_DIR%" mkdir "%PACKAGE_DIR%"

REM 检查 pip 是否可用
where pip >nul 2>&1
if errorlevel 1 (
    echo 错误: 找不到 pip 命令，请先安装 pip
    exit /b 1
)

echo.
echo 开始下载依赖包...
echo 这可能需要几分钟时间，请耐心等待...
echo.

REM 下载所有依赖包
pip download -r %REQUIREMENTS% -d %PACKAGE_DIR%

if errorlevel 1 (
    echo.
    echo 错误: 下载失败，请检查网络连接和 pip 配置
    exit /b 1
)

echo.
echo ==========================================
echo 下载完成！
echo ==========================================
echo.
echo 依赖包保存在: %PACKAGE_DIR% 目录
echo.
echo 下一步:
echo 1. 将 packages 目录打包为 zip 文件
echo 2. 将打包文件传输到内网机器
echo 3. 在内网机器上解压并安装:
echo    pip install --no-index --find-links packages -r requirements.txt
echo.

pause

