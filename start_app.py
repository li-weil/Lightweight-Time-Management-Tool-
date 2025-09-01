#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
专注时间管理器启动脚本
"""

import sys
import os
import subprocess

def check_python_version():
    """检查Python版本"""
    if sys.version_info < (3, 6):
        print("错误: 需要Python 3.6或更高版本")
        print(f"当前版本: {sys.version}")
        return False
    return True

def check_dependencies():
    """检查依赖项"""
    try:
        import pygame
        print("✓ pygame已安装")
        return True
    except ImportError:
        print("正在安装pygame...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "pygame"])
            print("✓ pygame安装成功")
            return True
        except subprocess.CalledProcessError:
            print("✗ pygame安装失败")
            return False

def check_music_file():
    """检查音乐文件"""
    music_file = "Deep Sleep Music - Waterfall.mp3"
    if os.path.exists(music_file):
        print(f"✓ 找到音乐文件: {music_file}")
        return True
    else:
        print(f"⚠ 警告: 未找到音乐文件 {music_file}")
        print("   应用程序将无法播放背景音乐")
        return False

def main():
    """主函数"""
    # 设置控制台编码为UTF-8
    import os
    if os.name == 'nt':  # Windows
        os.system('chcp 65001 >nul')
    
    print("=" * 50)
    print("专注时间管理器")
    print("=" * 50)
    
    # 检查Python版本
    if not check_python_version():
        input("按回车键退出...")
        return
    
    # 检查依赖项
    if not check_dependencies():
        input("按回车键退出...")
        return
    
    # 检查音乐文件
    check_music_file()
    
    print("\n正在启动应用程序...")
    print("=" * 50)
    
    try:
        # 导入并运行主应用程序
        from focus_timer import main as run_app
        run_app()
    except Exception as e:
        print(f"启动失败: {e}")
        input("按回车键退出...")

if __name__ == "__main__":
    main()
