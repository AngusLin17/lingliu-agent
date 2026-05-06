@echo off
cd /d "%~dp0"
title LingLiu Agent - 启动中...

echo ============================================
echo     LingLiu - 视频号创作者Agent
echo     AI 涨粉助手 - 腾讯PCG比赛作品
echo ============================================
echo.

:: 检查 Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [错误] 未检测到 Python，请先安装 Python 3.8+
    echo 下载地址：https://www.python.org/downloads/
    pause
    exit /b 1
)
echo [OK] Python 已检测

:: 检查 .env 文件
if not exist ".env" (
    if exist ".env.example" (
        copy ".env.example" ".env" >nul
        echo [信息] 已从 .env.example 创建 .env 文件
        echo [信息] 请编辑 .env 填入 DeepSeek API Key
        echo [信息] 获取地址：https://platform.deepseek.com
        echo.
        start notepad ".env"
        pause
        exit /b 1
    ) else (
        echo [错误] 缺少 .env 文件
        pause
        exit /b 1
    )
)
echo [OK] API 配置就绪

:: 创建虚拟环境
if not exist "venv" (
    echo [..] 正在创建虚拟环境...
    python -m venv venv
    if %errorlevel% neq 0 (
        echo [错误] 创建虚拟环境失败
        pause
        exit /b 1
    )
    echo [OK] 虚拟环境已创建
)

:: 安装依赖
echo [..] 正在安装依赖...
call venv\Scriptsctivate.bat
pip install -r requirements.txt -q
if %errorlevel% neq 0 (
    echo [错误] 依赖安装失败
    pause
    exit /b 1
)
echo [OK] 依赖安装完成

:: 启动服务
echo.
echo ============================================
echo   [OK] 一切就绪，正在打开浏览器...
echo   http://localhost:5000
echo   按 Ctrl+C 停止服务
echo ============================================
echo.

:: 打开浏览器
start http://localhost:5000

:: 启动 Flask
python app.py
if %errorlevel% neq 0 (
    echo.
    echo [错误] 启动失败，请查看上方报错
    pause
)

deactivate
