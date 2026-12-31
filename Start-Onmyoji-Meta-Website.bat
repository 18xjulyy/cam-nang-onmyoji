@echo off
title HEIAN CODEX - Onmyoji Meta Hub Server (http://127.0.0.1:8765)
cd /d "%~dp0"
start "" "http://127.0.0.1:8765"
python server.py 8765
