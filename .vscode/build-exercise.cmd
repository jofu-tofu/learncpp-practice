@echo off
setlocal DisableDelayedExpansion
if not defined LEARNCPP_EXERCISE goto :noExercise
pushd "%LEARNCPP_EXERCISE%" || exit /b 1
if not exist "main.cpp" goto :noExercise

set "VSWHERE=%ProgramFiles(x86)%\Microsoft Visual Studio\Installer\vswhere.exe"
if not exist "%VSWHERE%" goto :noCompiler
set "VSROOT="
for /f "usebackq delims=" %%I in (`"%VSWHERE%" -latest -products * -requires Microsoft.VisualStudio.Component.VC.Tools.x86.x64 -property installationPath`) do set "VSROOT=%%I"
if not defined VSROOT goto :noCompiler
set "PATH=%ProgramFiles(x86)%\Microsoft Visual Studio\Installer;%PATH%"
call "%VSROOT%\VC\Auxiliary\Build\vcvars64.bat" || exit /b 1

cl /nologo /EHsc /W4 /std:c++20 /FC *.cpp /Fe:practice.exe
if errorlevel 1 exit /b 1
.\practice.exe
exit /b %errorlevel%

:noExercise
echo Open a file inside an exercise folder containing main.cpp, then build again.
exit /b 1

:noCompiler
echo Could not find the Visual Studio C++ build tools for x64.
exit /b 1
