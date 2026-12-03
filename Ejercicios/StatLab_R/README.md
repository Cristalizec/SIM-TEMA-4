# StatLab R | Unidad 4
Laboratorio independiente en R + Shiny, con interfaz web local en RStudio. No requiere Python ni Java ni una base de datos.

## Inicio en Windows
1. Instala R y RStudio Desktop si aún no los tienes: https://cran.r-project.org/ y https://posit.co/download/rstudio-desktop/.
2. Descomprime el ZIP, abre `StatLab_R.Rproj` en RStudio y luego `app.R`.
3. En la consola de RStudio ejecuta, una sola vez:
```r
install.packages("shiny", repos="https://cloud.r-project.org")
```
4. Presiona **Run App** en `app.R`, o ejecuta:
```r
shiny::runApp(".")
```
5. Selecciona un módulo, cambia los parámetros y presiona Ejecutar / simular. Puedes exportar los resultados a CSV.

## Archivos
- `app.R`: interfaz Shiny, gráficos y exportación.
- `engine.R`: seis módulos de cálculo y simulación.
- `test_engine.R`: pruebas del motor (desde la consola: `source("test_engine.R")`).
- `GUIA_PRACTICA.md`: guía de fórmulas y estructura para redactar el reporte.

**Validación:** el código fue construido y revisado estáticamente; no se ejecutó en este entorno porque R no estaba instalado. Antes de entregar, corre `source("test_engine.R")` y abre los seis módulos.

Utiliza punto decimal y separa los valores con comas. Los datos de ejemplo son ficticios.
