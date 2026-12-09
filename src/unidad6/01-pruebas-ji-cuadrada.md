# 6.1 Pruebas ji cuadrada

Las pruebas de esta sección se aplican a datos de conteo: frecuencias de categorías, como las de la Unidad 1. Todas comparan frecuencias **observadas** con frecuencias **esperadas** bajo la hipótesis nula mediante el estadístico de Pearson (1900),

\\[
X^2 = \sum\_{\text{celdas}} \frac{(O - E)^2}{E},
\\]

y todas se justifican con el teorema de Wilks (sección 5.2.2).

---

## 6.1.1 Bondad de ajuste

Sea una variable categórica con categorías \\(1, \dots, k\\) y probabilidades \\(p\_1, \dots, p\_k\\). En \\(n\\) observaciones independientes, las frecuencias \\((N\_1, \dots, N\_k)\\) tienen **distribución multinomial**:

\\[
\mathbb{P}(N\_1 = n\_1, \dots, N\_k = n\_k) = \frac{n!}{n\_1!\cdots n\_k!}\\, p\_1^{n\_1}\cdots p\_k^{n\_k}, \qquad \sum\_j n\_j = n .
\\]

Cada \\(N\_j\\) es marginalmente \\(\mathrm{Bin}(n, p\_j)\\), de modo que \\(\mathbb{E}[N\_j] = np\_j\\).

Para \\(H\_0 : p\_j = p\_{j0}\\), \\(j = 1, \dots, k\\), con \\(p\_{j0}\\) especificadas, las frecuencias esperadas son \\(E\_j = np\_{j0}\\) y el estadístico es

\\[
X^2 = \sum\_{j=1}^k \frac{(N\_j - np\_{j0})^2}{np\_{j0}} .
\\]

**Teorema 6.1.** Bajo \\(H\_0\\), \\(X^2 \xrightarrow{d} \chi^2\_{k-1}\\) cuando \\(n \to \infty\\).

*Demostración para \\(k = 2\\).* Con \\(N\_2 = n - N\_1\\) y \\(p\_{20} = 1 - p\_{10}\\), se tiene \\(N\_2 - np\_{20} = -(N\_1 - np\_{10})\\), y

\\[
X^2 = (N\_1 - np\_{10})^2\Big(\frac{1}{np\_{10}} + \frac{1}{np\_{20}}\Big) = \frac{(N\_1 - np\_{10})^2}{np\_{10}(1 - p\_{10})} = Z^2,
\\]

donde \\(Z\\) es el estadístico de la prueba de puntaje para una proporción (sección 5.3.3). Por el teorema central del límite, \\(Z \xrightarrow{d} \mathcal{N}(0,1)\\), y por mapeo continuo, \\(X^2 \xrightarrow{d} \chi^2\_1\\). \\(\blacksquare\\)

Para \\(k\\) general, la demostración usa el teorema central del límite multivariado para el vector \\((N\_1, \dots, N\_k)\\), cuya matriz de covarianzas es singular porque las frecuencias suman \\(n\\); esa singularidad es la que reduce los grados de libertad de \\(k\\) a \\(k-1\\) (Casella y Berger, 2002, sección 10.3). Otra vía es el teorema de Wilks: el estadístico de razón de verosimilitudes multinomial es

\\[
G^2 = -2\ln\Lambda = 2\sum\_{j=1}^k N\_j \ln\frac{N\_j}{np\_{j0}},
\\]

\\(H\_0\\) fija \\(k-1\\) parámetros libres, y un desarrollo de Taylor de \\(x\ln(x/a)\\) alrededor de \\(x = a\\) muestra que \\(G^2 - X^2 \xrightarrow{P} 0\\) (ejercicio 3).

La prueba rechaza \\(H\_0\\) cuando \\(X^2 > \chi^2\_{\alpha, k-1}\\). Valores grandes indican que las frecuencias observadas se apartan de las esperadas más de lo que explicaría el azar.

**Condición de validez.** La aproximación es aceptable cuando todas las frecuencias esperadas son al menos 5 (regla de Cochran, que admite hasta un 20 % de celdas con \\(E\_j\\) entre 1 y 5). Si no se cumple, se agrupan categorías contiguas.

**Ejemplo 6.2 (Mendel).** En uno de sus experimentos con chícharos, Mendel (1866) clasificó 556 semillas de la segunda generación de un cruce dihíbrido. La teoría predice las proporciones \\(9:3:3:1\\).

| Fenotipo | Redonda amarilla | Redonda verde | Rugosa amarilla | Rugosa verde |
|---|---|---|---|---|
| Observado | 315 | 108 | 101 | 32 |
| Esperado | 312.75 | 104.25 | 104.25 | 34.75 |

\\[
X^2 = \frac{2.25^2}{312.75} + \frac{3.75^2}{104.25} + \frac{3.25^2}{104.25} + \frac{2.75^2}{34.75} = 0.470,
\\]

con \\(k - 1 = 3\\) grados de libertad y valor p \\(0.925\\). El ajuste es excelente. Fisher (1936) observó que el ajuste del conjunto de los experimentos de Mendel era *demasiado* bueno: valores p cercanos a 1 en muchas pruebas son también improbables bajo \\(H\_0\\), porque el valor p es uniforme (proposición 5.7). La controversia sobre el posible origen de ese exceso de ajuste sigue abierta.

**Parámetros estimados.** Con frecuencia \\(H\_0\\) no especifica las \\(p\_{j0}\\) por completo, sino una familia: por ejemplo, que los datos provienen de una Poisson con \\(\lambda\\) desconocido. Entonces se estiman los \\(m\\) parámetros por máxima verosimilitud **a partir de las frecuencias agrupadas**, se calculan las \\(E\_j\\) con los valores estimados, y

\\[
X^2 \xrightarrow{d} \chi^2\_{k-1-m} \quad \text{bajo } H\_0 .
\\]

Se pierde un grado de libertad por cada parámetro estimado. En la práctica se suele estimar con los datos sin agrupar (por ejemplo, \\(\hat{\lambda} = \bar{x}\\)), lo cual hace que la distribución límite quede entre \\(\chi^2\_{k-1-m}\\) y \\(\chi^2\_{k-1}\\); la diferencia es pequeña cuando \\(k\\) es grande frente a \\(m\\).

---

## 6.1.2 Independencia y homogeneidad en tablas de contingencia

Considérese una tabla de contingencia \\(r \times c\\) con frecuencias \\(N\_{jl}\\) (sección 1.1.2). Hay dos diseños que conducen a la misma tabla y al mismo cálculo.

**Independencia.** Se toma una muestra de \\(n\\) unidades y en cada una se observan dos variables categóricas \\(X\\) y \\(Y\\). Las \\(rc\\) frecuencias son multinomiales con probabilidades \\(p\_{jl}\\), y la hipótesis es

\\[
H\_0 : p\_{jl} = p\_{j\cdot}\\,p\_{\cdot l} \quad \text{para todo } j, l .
\\]

Bajo \\(H\_0\\), los EMV de las marginales son \\(\hat{p}\_{j\cdot} = N\_{j\cdot}/n\\) y \\(\hat{p}\_{\cdot l} = N\_{\cdot l}/n\\) (ejercicio 5), y las frecuencias esperadas estimadas son

\\[
\hat{E}\_{jl} = n\\,\hat{p}\_{j\cdot}\\,\hat{p}\_{\cdot l} = \frac{N\_{j\cdot}\\,N\_{\cdot l}}{n} .
\\]

El estadístico es \\(X^2 = \sum\_{j,l}(N\_{jl} - \hat{E}\_{jl})^2/\hat{E}\_{jl}\\). Sin restricciones hay \\(rc - 1\\) parámetros libres; bajo \\(H\_0\\), \\((r - 1) + (c - 1)\\). La diferencia da los grados de libertad:

\\[
X^2 \xrightarrow{d} \chi^2\_{(r-1)(c-1)} \quad \text{bajo } H\_0 .
\\]

**Homogeneidad.** Se toman muestras independientes de \\(r\\) poblaciones, de tamaños \\(n\_1, \dots, n\_r\\) fijados de antemano, y en cada una se clasifica a las unidades según una variable con \\(c\\) categorías. La hipótesis es que la distribución de la variable es la misma en las \\(r\\) poblaciones. Las frecuencias esperadas, los grados de libertad y el estadístico resultan idénticos a los del caso de independencia (ejercicio 6). La diferencia está en la interpretación: en el diseño de homogeneidad los totales por renglón no son aleatorios.

**Ejemplo 6.3.** Se preguntó a 200 estudiantes por su nivel de satisfacción con los servicios de la biblioteca, según su turno (datos ilustrativos):

| | Baja | Media | Alta | Total |
|---|---|---|---|---|
| Matutino | 20 (27) | 50 (51) | 50 (42) | 120 |
| Vespertino | 25 (18) | 35 (34) | 20 (28) | 80 |
| Total | 45 | 85 | 70 | 200 |

Entre paréntesis aparecen las frecuencias esperadas bajo independencia. Se obtiene \\(X^2 = 8.40\\) con \\((2-1)(3-1) = 2\\) grados de libertad, y valor p \\(0.015\\). Al nivel 0.05 se rechaza la independencia. Para ver **dónde** está la asociación se examinan los **residuos de Pearson** \\((N\_{jl} - \hat{E}\_{jl})/\sqrt{\hat{E}\_{jl}}\\):

| | Baja | Media | Alta |
|---|---|---|---|
| Matutino | \\(-1.35\\) | \\(-0.14\\) | \\(1.23\\) |
| Vespertino | \\(1.65\\) | \\(0.17\\) | \\(-1.51\\) |

El turno vespertino tiene más insatisfechos y menos satisfechos de lo esperado; la categoría media no aporta a la diferencia. Las distribuciones condicionales lo confirman: la proporción de satisfacción alta es 0.42 en el turno matutino y 0.25 en el vespertino.

**Tablas \\(2 \times 2\\).** Con \\(r = c = 2\\), la prueba ji cuadrada es equivalente a la prueba \\(z\\) de dos proporciones (ejercicio 13 de la Unidad 5). Para la tabla agregada del ejemplo 1.8 se obtiene \\(X^2 = 2.31\\) y valor p \\(0.128\\). Muchos programas aplican por omisión la **corrección de continuidad de Yates** en tablas \\(2 \times 2\\), que resta 0.5 a cada \\(|N\_{jl} - \hat{E}\_{jl}|\\); en `stats.chi2_contingency` se desactiva con `correction=False`. Al reportar un resultado hay que indicar si se usó.

La prueba ji cuadrada detecta asociación, pero no mide su intensidad ni su dirección, y con muestras grandes declara significativas asociaciones muy débiles. Debe acompañarse de las distribuciones condicionales o de una medida de asociación.
