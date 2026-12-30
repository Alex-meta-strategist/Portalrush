@echo off
chcp 65001 >nul
title PortalRush
cd /d "%~dp0"
set PYTHON=
py -3 -c "import sys" >nul 2>nul && set PYTHON=py -3
if not defined PYTHON python -c "import sys" >nul 2>nul && set PYTHON=python
if not defined PYTHON (
  echo Il manque Python sur ce PC.
  echo Installe-le depuis https://www.python.org/downloads/ en cochant "Add python.exe to PATH",
  echo puis relance ce fichier.
  pause
  exit /b 1
)
%PYTHON% programme\donjons.py
pause
