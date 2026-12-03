# PySimulation | Unidad 4
Proyecto de escritorio independiente en Python, Tkinter, NumPy, SciPy y Matplotlib. Interfaz verde, con seis módulos, gráficas, interpretación y CSV.

## Inicio en Windows (PowerShell)
Instala Python 3.10 o posterior con Tcl/Tk: https://www.python.org/downloads/. Descomprime y abre la carpeta en VS Code o en una terminal.
```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```
No se necesita activar el entorno virtual. Si `py` no existe, sustituye el primer comando por `python -m venv .venv`. Para las próximas ejecuciones basta el último comando. También puedes usar `INICIAR.bat` después de instalar Python; prepara las dependencias si todavía no existe el entorno.

## Pruebas
```powershell
.\.venv\Scripts\python.exe -m unittest -v
```
Comprobado con los seis módulos por defecto, media/varianza, resultados de colas, entrada inválida y apertura/renderizado de la interfaz bajo pantalla virtual Linux. No se comprobó en Windows. Los datos de ejemplo son ficticios.

## Archivos
- `main.py`: interfaz Tkinter y gráficos Matplotlib.
- `engine.py`: cálculos y simulaciones con SciPy y NumPy.
- `test_engine.py`: pruebas automáticas.
- `requirements.txt`: bibliotecas.
- `GUIA_PRACTICA.md`: fórmulas y estructura del reporte.

Usa punto decimal y separa los valores con comas.
