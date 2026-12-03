# Guía para el reporte de práctica — Unidad 4

**Tema:** Lenguajes de simulación. **Fecha:** [completar]. **Alumno:** [completar].

## Introducción
La simulación computacional permite representar sistemas mediante modelos matemáticos y experimentar con sus parámetros. Esta práctica integra métodos estadísticos descriptivos, generación de variables aleatorias, modelos de colas, inventarios y pruebas de hipótesis. Se utilizan datos ficticios para estudiar su comportamiento y sus restricciones.

## Objetivo
Implementar y analizar veinte métodos matemáticos agrupados en seis módulos, contrastando los resultados teóricos con experimentos de simulación cuando corresponda.

## Marco teórico: 20 métodos

| N.º | Subtema | Método | Fórmula |
|---:|---|---|---|
|1|4.1|Media|Σxᵢ/n|
|2|4.1|Varianza muestral|Σ(xᵢ−x̄)²/(n−1)|
|3|4.1|Desviación estándar|√s²|
|4|4.2|Uniforme|a+(b−a)U|
|5|4.2|Intervalo t|x̄ ± t·s/√n|
|6|4.2|Réplicas aproximadas|ceil((z·s/e)²), mínimo 2|
|7|4.3.1|Utilización|λ/μ|
|8|4.3.1|Clientes en sistema|λ/(μ−λ)|
|9|4.3.1|Clientes en fila|λ²/[μ(μ−λ)]|
|10|4.3.1|Tiempo total|1/(μ−λ)|
|11|4.3.1|Tiempo en fila|λ/[μ(μ−λ)]|
|12|4.3.2|EOQ|√(2DS/H)|
|13|4.3.2|Punto de reorden|d·L|
|14|4.3.2|Costo anual relevante|DS/Q+QH/2|
|15|4.4.1|t de Student|(x̄−μ₀)/(s/√n)|
|16|4.4.1|t de Welch|(x̄₁−x̄₂)/√(s₁²/n₁+s₂²/n₂)|
|17|4.4.1|ANOVA|MS entre/MS dentro|
|18|4.4.1|Regresión|ŷ=β₀+β₁x|
|19|4.4.2|Chi-cuadrada|Σ(Oᵢ−Eᵢ)²/Eᵢ|
|20|4.4.2|Kolmogorov-Smirnov|sup \|Fₙ(x)−F₀(x)\| |

El intervalo de confianza muestra dos límites, y la regresión dos coeficientes; cada uno se cuenta como un método. Las métricas simuladas adicionales no se incluyen en los veinte métodos. λ y μ son tasas por hora, con λ<μ; los tiempos del programa se convierten a minutos. En inventarios se usa un año de 365 días, demanda Poisson diaria y reposición con ventas perdidas; la teoría EOQ presupone demanda constante. Las pruebas de hipótesis no demuestran equivalencia ni validación integral del modelo; se deben verificar sus supuestos.

## Desarrollo y evidencia
1. Abre el proyecto y ejecuta cada uno de los seis módulos con los datos precargados.
2. Guarda una captura de la tabla y otra de la gráfica para cada módulo. Exporta los CSV.
3. Repite con nuevos parámetros. En colas, aumenta λ sin superar μ; observa el tiempo de espera. En inventarios, cambia el tiempo de entrega y compara ventas perdidas.
4. Para cada módulo anota: datos de entrada, fórmulas, resultados, interpretación y limitaciones. Incluye fragmentos del código fuente que implementan los cálculos.

| Módulo | Resultado observado | Interpretación | Evidencia |
|---|---|---|---|
| Estadística descriptiva | [completar] | [completar] | [captura] |
| Variables aleatorias | [completar] | [completar] | [captura] |
| Líneas de espera | [completar] | [completar] | [captura] |
| Inventarios | [completar] | [completar] | [captura] |
| Pruebas paramétricas | [completar] | [completar] | [captura] |
| Pruebas no paramétricas | [completar] | [completar] | [captura] |

## Comprobaciones manuales comunes
- Datos 4, 6, 5, 8, 7: media = 30/5 = 6; varianza = 10/4 = 2.5; desviación = √2.5 ≈ 1.58114.
- M/M/1: λ=10, μ=15 clientes/hora. ρ=0.666667; L=2; Lq=1.333333; W=12 minutos; Wq=8 minutos. La corrida aleatoria no tiene que coincidir exactamente.
- Inventario: D=3600, S=120, H=20, L=3. EOQ=√43200≈207.846; PR=(3600/365)×3≈29.589; costo teórico anual ≈4156.922.

## Conclusión
[Redactar a partir de los resultados realmente obtenidos. Explicar la diferencia entre resultados teóricos y aleatorios, los supuestos del modelo y las limitaciones de las pruebas de hipótesis.]

## Referencias de consulta
- NIST/SEMATECH e-Handbook of Statistical Methods: https://www.itl.nist.gov/div898/handbook/
- Documentación de R stats: https://stat.ethz.ch/R-manual/R-devel/library/stats/html/00Index.html
- Documentación de SciPy stats: https://docs.scipy.org/doc/scipy/reference/stats.html
- Documentación Java: https://docs.oracle.com/en/java/javase/17/docs/api/

Este archivo es una guía editable, no un reporte final con evidencias de ejecución del alumno. La selección de veinte métodos es una propuesta académica, no una lista obligatoria confirmada por el profesor.
