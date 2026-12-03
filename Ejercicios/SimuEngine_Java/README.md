# SimuEngine Java | Unidad 4
Aplicación de escritorio en Java Swing, con interfaz oscura, gráficas propias y cálculo numérico independiente. No requiere Maven ni bibliotecas adicionales.

## Inicio en Windows
Instala Java 17 o posterior (JDK recomendado). Por ejemplo: https://adoptium.net/.
Descomprime y abre `INICIAR.bat`, o desde PowerShell en la carpeta del proyecto:
```powershell
java -version
java -jar SimuEngine.jar
```
El JAR está precompilado para Java 17 y contiene todos los módulos.

## Compilar y ejecutar el código fuente (opcional)
```powershell
New-Item -ItemType Directory -Force out
javac -encoding UTF-8 --release 17 -d out src/Engine.java src/Special.java src/Main.java src/TestEngine.java
java -cp out TestEngine
java -cp out Main
```

## Archivos
- `src/Main.java`: interfaz Swing, gráficas y CSV.
- `src/Engine.java`: seis módulos y modelos de simulación.
- `src/Special.java`: funciones de distribución numéricas.
- `src/TestEngine.java`: pruebas.
- `SimuEngine.jar`: ejecutable compilado.
- `GUIA_PRACTICA.md`: fórmulas y estructura del reporte.

**Validación:** compilado para Java 17 y ejecutado con OpenJDK 21. Se comprobaron los seis módulos, valores de referencia (cuantiles normal/t, probabilidades t, F y chi-cuadrada) y renderizado de gráficos en pantalla virtual Linux. No se comprobó en Windows.
**Limitación:** el p-valor de Kolmogorov-Smirnov se aproxima mediante la distribución límite con corrección de tamaño muestral, no es exacto. El estadístico D sí se calcula directamente; para muestras pequeñas o decisiones cercanas a α, verifica el p-valor con R o SciPy. La demanda anual se limita a 3 650 000 para acotar el tiempo de simulación.
Los datos de ejemplo son ficticios. Usa punto decimal y comas entre valores.
