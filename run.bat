@echo off
cd C:\Users\mason\Documents\Project\Python
rmdir /s /q dist
pyinstaller --onefile --name=Tensile utility.py get_data.py materials.py mech.py tensile_test.py analysis.py exception_handling.py plot.py main.py
del /f /q *.spec
rmdir /s /q build
rmdir /s /q __pycache__
cd C:\Users\mason\Documents\Project\Python\dist
Tensile.exe
pause
