@echo off
chcp 65001 >nul
echo ================================================
echo            专注时间管理器
echo ================================================
echo.

REM 检查Python是否安装
python --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未找到Python，请先安装Python 3.6或更高版本
    echo 下载地址: https://www.python.org/downloads/
    echo.
    pause
    exit /b 1
)

REM 检查依赖项是否安装
echo [信息] 检查依赖项...
pip show pygame >nul 2>&1
if errorlevel 1 (
    echo [信息] 正在安装依赖项...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo [错误] 依赖项安装失败
        echo.
        pause
        exit /b 1
    )
)

REM 检查音乐文件是否存在
if not exist "Deep Sleep Music - Waterfall.mp3" (
    echo [警告] 未找到音乐文件 "Deep Sleep Music - Waterfall.mp3"
    echo [警告] 应用程序将无法播放背景音乐
    echo.
)

echo [信息] 启动应用程序...
echo ================================================
python focus_timer.py

pause
