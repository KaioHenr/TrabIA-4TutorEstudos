@echo off
setlocal
cd /d "%~dp0"
title Commit 1 - Heitor

set "REPO=https://github.com/KaioHenr/TrabIA-4TutorEstudos.git"
if defined TUTOR_REPO set "REPO=%TUTOR_REPO%"
set "PASTA=%~dp0TrabIA-4TutorEstudos"
set "REQUISITO=tutor_estudos\contratos.py"

echo ============================================================
echo   Grupo 4 - Commit 1 de 5 (Heitor)
echo ============================================================
echo.

where git >nul 2>nul
if errorlevel 1 (
  echo [ERRO] Git nao encontrado. Instale em https://git-scm.com e rode de novo.
  goto fim
)

if exist "%PASTA%\.git" (
  echo Atualizando o repositorio...
  git -C "%PASTA%" pull
  if errorlevel 1 goto erro
) else (
  echo Baixando o repositorio...
  git clone "%REPO%" "%PASTA%"
  if errorlevel 1 goto erro
)

if not exist "%PASTA%\%REQUISITO%" (
  echo.
  echo [ESPERE] A parte de Samiya ainda nao esta no GitHub.
  echo Espere Samiya avisar que fez o push e rode este arquivo de novo.
  goto fim
)

echo.
set "NOME="
set "EMAIL="
set /p "NOME=Seu nome de usuario no GitHub: "
set /p "EMAIL=Seu e-mail do GitHub: "
if "%NOME%"=="" goto semdados
if "%EMAIL%"=="" goto semdados
git -C "%PASTA%" config user.name "%NOME%"
git -C "%PASTA%" config user.email "%EMAIL%"

if exist "%~dp0remover.txt" (
  echo Removendo arquivos antigos...
  for /f "usebackq delims=" %%L in ("%~dp0remover.txt") do git -C "%PASTA%" rm -r -q --ignore-unmatch "%%L"
)

echo Copiando os seus arquivos...
xcopy "%~dp0arquivos\*" "%PASTA%\" /E /I /Y /Q >nul
if errorlevel 1 goto erro

git -C "%PASTA%" add -A
git -C "%PASTA%" commit -F "%~dp0mensagem_commit.txt"
if errorlevel 1 goto erro

echo.
echo Enviando para o GitHub (pode abrir uma janela de login)...
git -C "%PASTA%" push
if errorlevel 1 goto erro

echo.
echo ============================================================
echo   PRONTO! Commit 1 enviado. Avise o grupo: agora e a vez de Samiya.
echo ============================================================
goto fim

:semdados
echo [ERRO] Nome e e-mail sao obrigatorios. Rode de novo.
goto fim

:erro
echo.
echo [ERRO] Algo deu errado (veja a mensagem acima). Nada foi perdido; tente de novo
echo ou mande um print para o grupo.

:fim
echo.
pause
