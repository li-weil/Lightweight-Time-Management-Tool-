# 专注时间管理器 PowerShell 启动脚本
# Focus Time Manager PowerShell Launcher

# 设置控制台编码为UTF-8
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$OutputEncoding = [System.Text.Encoding]::UTF8

Write-Host "================================================" -ForegroundColor Cyan
Write-Host "            专注时间管理器" -ForegroundColor Yellow
Write-Host "            Focus Time Manager" -ForegroundColor Yellow
Write-Host "================================================" -ForegroundColor Cyan
Write-Host ""

# 检查Python是否安装
try {
    $pythonVersion = python --version 2>&1
    Write-Host "[信息] Python版本: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "[错误] 未找到Python，请先安装Python 3.6或更高版本" -ForegroundColor Red
    Write-Host "下载地址: https://www.python.org/downloads/" -ForegroundColor Yellow
    Write-Host ""
    Read-Host "按回车键退出"
    exit 1
}

# 检查依赖项
Write-Host "[信息] 检查依赖项..." -ForegroundColor Blue
try {
    python -c "import pygame" 2>$null
    Write-Host "[信息] pygame已安装" -ForegroundColor Green
} catch {
    Write-Host "[信息] 正在安装pygame..." -ForegroundColor Yellow
    try {
        pip install pygame
        Write-Host "[信息] pygame安装成功" -ForegroundColor Green
    } catch {
        Write-Host "[错误] pygame安装失败" -ForegroundColor Red
        Write-Host ""
        Read-Host "按回车键退出"
        exit 1
    }
}

# 检查音乐文件
$musicFile = "Deep Sleep Music - Waterfall.mp3"
if (Test-Path $musicFile) {
    Write-Host "[信息] 找到音乐文件: $musicFile" -ForegroundColor Green
} else {
    Write-Host "[警告] 未找到音乐文件: $musicFile" -ForegroundColor Yellow
    Write-Host "[警告] 应用程序将无法播放背景音乐" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "[信息] 启动应用程序..." -ForegroundColor Blue
Write-Host "================================================" -ForegroundColor Cyan

# 启动应用程序
try {
    python focus_timer.py
} catch {
    Write-Host "[错误] 启动失败: $($_.Exception.Message)" -ForegroundColor Red
    Read-Host "按回车键退出"
}
