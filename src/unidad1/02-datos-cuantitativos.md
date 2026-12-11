# 1.2 Datos cuantitativos

En esta sección \\(x\_1, \dots, x\_n\\) son los valores observados de una variable cuantitativa, y \\(x\_{(1)} \le x\_{(2)} \le \dots \le x\_{(n)}\\) son esos mismos valores ordenados de menor a mayor. La notación anticipa la de los estadísticos de orden (sección 2.3).

---

## 1.2.1 Tablas de frecuencia, histogramas y diagramas de tallo y hoja

Si la variable es discreta con pocos valores, la tabla de frecuencias se construye como en el caso categórico. Si es continua, o discreta con muchos valores, se agrupan los datos en intervalos.

**Definición 1.10 (Tabla de frecuencias agrupada).** Sean \\(t\_0 < t\_1 < \dots < t\_k\\) puntos tales que todos los datos caen en \\((t\_0, t\_k]\\). Las **clases** son los intervalos \\(I\_j = (t\_{j-1}, t\_j]\\), de amplitud \\(h\_j = t\_j - t\_{j-1}\\). La frecuencia de la clase es \\(n\_j = \\#\\{i : x\_i \in I\_j\\}\\) y su frecuencia relativa es \\(f\_j = n\_j/n\\).

**Definición 1.11 (Histograma).** El **histograma en escala de densidad** es la función escalonada

\\[
\hat{f}(x) = \frac{f\_j}{h\_j} = \frac{n\_j}{n\\, h\_j}, \qquad x \in I\_j,
\\]

y \\(\hat{f}(x) = 0\\) fuera de \\((t\_0, t\_k]\\).

**Proposición 1.12.** \\(\hat{f}\\) es una densidad de probabilidad, y para cada clase \\(\int\_{I\_j} \hat{f}(x)\\, dx = f\_j\\).

*Demostración.* \\(\hat{f} \ge 0\\) y \\(\int\_{I\_j} \hat{f} = h\_j \cdot f\_j / h\_j = f\_j\\). Sumando sobre las clases, \\(\int\_{\mathbb{R}} \hat{f} = \sum\_j f\_j = 1\\). \\(\blacksquare\\)

La escala de densidad es la correcta cuando las clases tienen amplitudes distintas: el área, y no la altura, representa la proporción de datos. Además permite superponer al histograma una densidad teórica \\(f\_X\\) y compararlas directamente. En ese sentido el histograma es un primer **estimador de la densidad** de la población.

La elección del número de clases afecta mucho la forma del histograma. Pocas clases ocultan la estructura; demasiadas producen un perfil errático. Dos reglas usuales son la de **Sturges**, \\(k = \lceil 1 + \log\_2 n \rceil\\), adecuada para datos aproximadamente normales y \\(n\\) moderado, y la de **Freedman-Diaconis**, que fija la amplitud \\(h = 2\\,\mathrm{RIC}\\, n^{-1/3}\\), donde RIC es el rango intercuartílico (sección 1.2.3). Ninguna es definitiva; conviene probar varias.

La Figura 1.2 muestra el efecto sobre una misma muestra de 200 datos de una exponencial de media 2. Con cinco clases se pierde la caída rápida de la densidad cerca de cero; con la regla de Sturges (9 clases) la forma ya se reconoce, y con la de Freedman-Diaconis (26 clases) aparece más detalle, pero también más irregularidad en la cola.

<figure class="figura">
<img src="../img/unidad1/histogramas-clases.svg" alt="Tres histogramas en escala de densidad de la misma muestra, con la densidad exponencial superpuesta. Con 5 clases las barras son anchas y la primera queda muy por debajo del pico de la densidad en cero. Con 9 clases (Sturges) el perfil sigue la caída de la curva. Con 26 clases (Freedman-Diaconis) el perfil sigue la curva con más detalle y se vuelve irregular en la cola." width="760">
<figcaption><strong>Figura 1.2.</strong> Histogramas en escala de densidad de una muestra de 200 datos de una exponencial de media 2 (la de la práctica 1.2 del laboratorio, semilla 244), con tres reglas para el número de clases. La curva es la densidad teórica. Generada con <code>graficas/u1_histogramas.py</code>.</figcaption>
</figure>

El **diagrama de tallo y hoja** es un histograma que conserva los datos. Cada valor se separa en un tallo (los dígitos principales) y una hoja (el dígito siguiente). Por ejemplo, con las calificaciones 58, 62, 67, 67, 71, 73, 74, 78, 80, 85, 91:

```text
5 | 8
6 | 2 7 7
7 | 1 3 4 8
8 | 0 5
9 | 1
```

Leído de lado es un histograma con clases de amplitud 10, y además permite recuperar cada dato.

---

## 1.2.2 Medidas de posición, dispersión y forma

### Medidas de posición

**Definición 1.13.** La **media muestral** es \\(\bar{x} = \frac{1}{n}\sum\_{i=1}^n x\_i\\). La **mediana muestral** es

\\[
\tilde{x} = \begin{cases} x\_{((n+1)/2)}, & n \text{ impar}, \\\\[4pt] \tfrac{1}{2}\left(x\_{(n/2)} + x\_{(n/2+1)}\right), & n \text{ par}. \end{cases}
\\]

La **moda** es el valor (o la clase) de mayor frecuencia.

La media es el centro de gravedad de los datos: \\(\sum\_{i=1}^n (x\_i - \bar{x}) = 0\\). La mediana deja la mitad de los datos a cada lado. Ambas se caracterizan como soluciones de un problema de optimización.

**Teorema 1.14 (Caracterización variacional de la media y la mediana).**

1. La función \\(S(c) = \sum\_{i=1}^n (x\_i - c)^2\\) alcanza su mínimo único en \\(c = \bar{x}\\).
2. La función \\(D(c) = \sum\_{i=1}^n |x\_i - c|\\) alcanza su mínimo en \\(c = \tilde{x}\\). Si \\(n\\) es par, cualquier punto de \\([x\_{(n/2)}, x\_{(n/2+1)}]\\) también es un mínimo.

*Demostración.* (1) Sumando y restando \\(\bar{x}\\),

\\[
S(c) = \sum\_{i=1}^n (x\_i - \bar{x})^2 + 2(\bar{x} - c)\sum\_{i=1}^n (x\_i - \bar{x}) + n(\bar{x} - c)^2 = S(\bar{x}) + n(\bar{x} - c)^2,
\\]

porque la suma central vale cero. Luego \\(S(c) \ge S(\bar{x})\\), con igualdad solo si \\(c = \bar{x}\\).

(2) \\(D\\) es continua, convexa y lineal a trozos, con quiebres en los datos. Si \\(c\\) no coincide con ningún dato, su derivada es

\\[
D'(c) = \\#\\{i : x\_i < c\\} - \\#\\{i : x\_i > c\\}.
\\]

Si \\(n = 2m + 1\\): para \\(c < x\_{(m+1)}\\) hay a lo más \\(m\\) datos a la izquierda y al menos \\(m + 1\\) a la derecha, de modo que \\(D'(c) < 0\\); simétricamente, \\(D'(c) > 0\\) para \\(c > x\_{(m+1)}\\). El mínimo está en \\(x\_{(m+1)} = \tilde{x}\\). Si \\(n = 2m\\): \\(D'(c) < 0\\) para \\(c < x\_{(m)}\\) y \\(D'(c) > 0\\) para \\(c > x\_{(m+1)}\\), mientras que en el intervalo abierto \\((x\_{(m)}, x\_{(m+1)})\\) hay \\(m\\) datos a cada lado y \\(D'(c) = 0\\). Así, \\(D\\) es constante en \\([x\_{(m)}, x\_{(m+1)}]\\), que contiene a \\(\tilde{x}\\), y ese intervalo es el conjunto de mínimos. \\(\blacksquare\\)

La caracterización explica la diferencia práctica entre ambas medidas. La media penaliza las desviaciones al cuadrado y por eso un solo valor extremo la desplaza mucho; la mediana es **resistente**: se puede alterar arbitrariamente casi la mitad de los datos sin que se mueva más allá del rango de los restantes. En distribuciones asimétricas a la derecha (ingresos, tiempos de espera) suele ocurrir \\(\tilde{x} < \bar{x}\\).

### Medidas de dispersión

**Definición 1.15.** Sea \\(n \ge 2\\). La **varianza muestral** y la **desviación estándar muestral** son

\\[
s^2 = \frac{1}{n-1}\sum\_{i=1}^n (x\_i - \bar{x})^2, \qquad s = \sqrt{s^2}.
\\]

El **rango** es \\(x\_{(n)} - x\_{(1)}\\), y la **desviación media absoluta** respecto a la mediana es \\(\frac{1}{n}\sum\_{i=1}^n |x\_i - \tilde{x}|\\).

El divisor \\(n - 1\\) en lugar de \\(n\\) se justifica en la Unidad 3: con él, \\(S^2\\) es un estimador insesgado de la varianza poblacional. Por ahora basta observar que las \\(n\\) desviaciones \\(x\_i - \bar{x}\\) suman cero, de modo que solo \\(n - 1\\) de ellas son libres; esta cantidad recibirá el nombre de **grados de libertad**.

**Proposición 1.16 (Fórmula de cálculo).** \\(\displaystyle \sum\_{i=1}^n (x\_i - \bar{x})^2 = \sum\_{i=1}^n x\_i^2 - n\bar{x}^2.\\)

*Demostración.* Es el caso \\(c = 0\\) de la identidad \\(S(c) = S(\bar{x}) + n(\bar{x} - c)^2\\) del teorema 1.14. \\(\blacksquare\\)

La fórmula es la versión muestral de \\(\mathrm{Var}(X) = \mathbb{E}[X^2] - (\mathbb{E}[X])^2\\). En aritmética de punto flotante es numéricamente inestable cuando \\(\bar{x}\\) es grande respecto a \\(s\\); los programas usan la definición o algoritmos de una pasada como el de Welford.

La desviación estándar se interpreta mediante una versión empírica de la desigualdad de Chebyshev.

**Proposición 1.17 (Chebyshev para datos).** Supóngase \\(s > 0\\), es decir, que no todos los datos son iguales. Para todo \\(k > 0\\), la proporción de datos con \\(|x\_i - \bar{x}| \ge k s\\) es a lo más \\(\dfrac{n-1}{n k^2} < \dfrac{1}{k^2}\\).

*Demostración.* Sea \\(m = \\#\\{i : |x\_i - \bar{x}| \ge ks\\}\\). Entonces

\\[
(n-1)s^2 = \sum\_{i=1}^n (x\_i - \bar{x})^2 \ge \sum\_{i : |x\_i - \bar{x}| \ge ks} (x\_i - \bar{x})^2 \ge m k^2 s^2 .
\\]

Dividiendo entre \\(nk^2s^2 > 0\\) se obtiene \\(m/n \le (n-1)/(nk^2)\\). \\(\blacksquare\\)

La hipótesis \\(s > 0\\) es necesaria: si todos los datos son iguales, todos cumplen \\(|x\_i - \bar{x}| \ge k \cdot 0\\) y la proporción es 1.

Así, cualquier conjunto de datos no constante tiene al menos el 75 % de sus valores a menos de dos desviaciones estándar de la media. Para datos con forma aproximadamente normal la proporción es mucho mayor, cerca del 95 %.

### Medidas de forma

**Definición 1.18 (Momentos muestrales).** Supóngase que no todos los datos son iguales, de modo que \\(m\_2 > 0\\). El **momento muestral centrado de orden \\(r\\)** es \\(m\_r = \frac{1}{n}\sum\_{i=1}^n (x\_i - \bar{x})^r\\). El **coeficiente de asimetría** y el **coeficiente de curtosis (en exceso)** son

\\[
g\_1 = \frac{m\_3}{m\_2^{3/2}}, \qquad g\_2 = \frac{m\_4}{m\_2^2} - 3.
\\]

Son las versiones muestrales de \\(\mathbb{E}[(X - \mu)^3]/\sigma^3\\) y \\(\mathbb{E}[(X - \mu)^4]/\sigma^4 - 3\\). Ambos son adimensionales. \\(g\_1 > 0\\) indica cola más larga a la derecha; \\(g\_1 < 0\\), a la izquierda. El término \\(-3\\) hace que la distribución normal tenga curtosis en exceso igual a cero; valores positivos indican colas más pesadas que las de la normal. Los programas suelen aplicar correcciones por tamaño de muestra, de modo que sus resultados pueden diferir ligeramente de estas fórmulas.

---

## 1.2.3 Cuantiles, diagramas de caja y valores atípicos

La función cuantil del libro de Probabilidad se aplica sin cambios a la distribución empírica.

**Definición 1.19 (Función de distribución empírica).** La **función de distribución empírica** de los datos es

\\[
F\_n(x) = \frac{1}{n}\\#\\{i : x\_i \le x\\}, \qquad x \in \mathbb{R}.
\\]

\\(F\_n\\) es la función de distribución de la medida \\(P\_n\\) de la proposición 1.4: es escalonada, continua por la derecha, y salta \\(1/n\\) en cada dato (o \\(k/n\\) si el dato se repite \\(k\\) veces).

**Definición 1.20 (Cuantil muestral).** Para \\(p \in (0,1)\\), el **cuantil muestral de orden \\(p\\)** es

\\[
Q\_n(p) = \inf\\{x \in \mathbb{R} : F\_n(x) \ge p\\}.
\\]

**Proposición 1.21.** \\(Q\_n(p) = x\_{(\lceil np \rceil)}\\), donde \\(\lceil \cdot \rceil\\) es la función techo.

*Demostración.* \\(F\_n(x\_{(k)}) \ge k/n\\), y \\(F\_n(x) \le (k-1)/n\\) para \\(x < x\_{(k)}\\) (pues a lo más \\(k-1\\) datos son menores que \\(x\_{(k)}\\)). Sea \\(k = \lceil np \rceil\\), de modo que \\(k - 1 < np \le k\\). Entonces \\(F\_n(x\_{(k)}) \ge k/n \ge p\\), mientras que para \\(x < x\_{(k)}\\) se tiene \\(F\_n(x) \le (k-1)/n < p\\). El ínfimo es, por tanto, \\(x\_{(k)}\\). \\(\blacksquare\\)

Los **cuartiles** son \\(Q\_1 = Q\_n(0.25)\\), \\(Q\_2 = Q\_n(0.5)\\) y \\(Q\_3 = Q\_n(0.75)\\); el **rango intercuartílico** es \\(\mathrm{RIC} = Q\_3 - Q\_1\\). Los **percentiles** son los cuantiles de orden \\(p = 0.01, 0.02, \dots, 0.99\\).

> **Advertencia sobre el software.** La definición 1.20 es la única coherente con la función cuantil de la teoría de probabilidad, y es la que se usa en todas las demostraciones del libro. Los programas, sin embargo, suelen interpolar entre estadísticos de orden; Hyndman y Fan (1996) catalogan nueve variantes. NumPy, R y Excel usan por omisión el método que interpola linealmente en la posición \\(1 + (n-1)p\\). Para reproducir la definición 1.20 en NumPy se escribe `np.quantile(x, p, method="inverted_cdf")`. Con muestras grandes las diferencias son despreciables; con muestras pequeñas conviene declarar qué método se usó. La mediana de la definición 1.13 promedia los dos valores centrales cuando \\(n\\) es par, y en ese caso no coincide con \\(Q\_n(0.5) = x\_{(n/2)}\\): es una convención que se mantiene por tradición y por el teorema 1.14.

**Definición 1.22 (Resumen de cinco números y diagrama de caja).** El **resumen de cinco números** es \\((x\_{(1)}, Q\_1, \tilde{x}, Q\_3, x\_{(n)})\\). El **diagrama de caja** dibuja una caja de \\(Q\_1\\) a \\(Q\_3\\) con una línea en la mediana, y traza los **bigotes** hasta el dato más extremo que no rebase las **cercas**

\\[
Q\_1 - 1.5\\,\mathrm{RIC} \quad \text{y} \quad Q\_3 + 1.5\\,\mathrm{RIC}.
\\]

Los datos fuera de las cercas se marcan individualmente como **posibles valores atípicos**.

La Figura 1.3 construye el diagrama para las once calificaciones de la sección 1.2.1 más un dato adicional, 35. Con la definición 1.20, \\(Q\_1 = x\_{(3)} = 62\\) y \\(Q\_3 = x\_{(9)} = 78\\); las cercas quedan en 38 y 102, los bigotes llegan a 58 y 91, y el 35 se marca aparte.

<figure class="figura">
<img src="../img/unidad1/diagrama-caja.svg" alt="Diagrama de caja horizontal sobre el eje de calificaciones, con los doce datos dibujados arriba. La caja va de Q1 = 62 a Q3 = 78, con la mediana en 72 y RIC = 16. Los bigotes llegan a 58 y 91. Dos líneas discontinuas marcan las cercas en 38 y 102. El dato 35 queda fuera de la cerca inferior y se marca como atípico." width="720">
<figcaption><strong>Figura 1.3.</strong> Diagrama de caja de las calificaciones 35, 58, 62, 67, 67, 71, 73, 74, 78, 80, 85 y 91, con los cuartiles de la definición 1.20 y la mediana de la definición 1.13. Generada con <code>graficas/u1_caja.py</code>.</figcaption>
</figure>

La constante 1.5, propuesta por Tukey, tiene una justificación probabilística.

**Ejemplo 1.23.** Si \\(X \sim \mathcal{N}(\mu, \sigma^2)\\), sus cuartiles poblacionales son \\(\mu \pm 0.6745\sigma\\) y su RIC es \\(1.349\sigma\\). La cerca superior queda en \\(\mu + (0.6745 + 1.5 \cdot 1.349)\sigma = \mu + 2.698\sigma\\), y

\\[
\mathbb{P}(|X - \mu| > 2.698\sigma) = 2\left(1 - \Phi(2.698)\right) \approx 0.0070.
\\]

En datos normales, solo cerca del 0.7 % de las observaciones caería fuera de las cercas. En una muestra de tamaño 100 es razonable esperar ninguno o uno; muchos más sugieren colas pesadas, asimetría o errores de registro. Un valor atípico no se elimina por serlo: se investiga.

---

## 1.2.4 Puntajes z y efecto de las transformaciones lineales

Los cambios de unidad (centímetros a pulgadas, grados Celsius a Fahrenheit) son transformaciones lineales \\(y\_i = a + b x\_i\\). Sus efectos sobre las medidas resumen son sencillos y conviene conocerlos de memoria.

**Proposición 1.24.** Si \\(y\_i = a + b x\_i\\) con \\(b \ne 0\\), entonces:

1. \\(\bar{y} = a + b\bar{x}\\) y \\(\tilde{y} = a + b\tilde{x}\\);
2. \\(s\_y^2 = b^2 s\_x^2\\) y \\(s\_y = |b|\\, s\_x\\);
3. \\(g\_1(y) = \operatorname{sgn}(b)\\, g\_1(x)\\) y \\(g\_2(y) = g\_2(x)\\);
4. si \\(b > 0\\), \\(Q\_n^{(y)}(p) = a + b\\, Q\_n^{(x)}(p)\\) para todo \\(p\\), y en consecuencia \\(\mathrm{RIC}\_y = b\\, \mathrm{RIC}\_x\\).

*Demostración.* (1) Por linealidad de la suma, \\(\bar{y} = a + b\bar{x}\\). La transformación es monótona, así que conserva (si \\(b > 0\\)) o invierte (si \\(b < 0\\)) el orden; en ambos casos los valores centrales de \\(y\\) son las imágenes de los de \\(x\\). (2) \\(y\_i - \bar{y} = b(x\_i - \bar{x})\\), de donde \\(s\_y^2 = b^2 s\_x^2\\). (3) Los momentos centrados cumplen \\(m\_r(y) = b^r m\_r(x)\\), de modo que \\(g\_1(y) = b^3 m\_3 / (b^2 m\_2)^{3/2} = (b^3/|b|^3)\\, g\_1(x)\\) y \\(g\_2(y) = b^4 m\_4/(b^4 m\_2^2) - 3 = g\_2(x)\\). (4) \\(F\_n^{(y)}(y) = F\_n^{(x)}((y - a)/b)\\) para \\(b > 0\\), y se sustituye en la definición 1.20. \\(\blacksquare\\)

Cuando \\(b < 0\\) el orden se invierte y los cuartiles se intercambian; con la definición 1.20 la relación \\(\mathrm{RIC}\_y = |b|\\,\mathrm{RIC}\_x\\) puede fallar por un salto entre estadísticos de orden consecutivos (ejercicio 9), aunque se cumple con los métodos de interpolación simétricos.

Las medidas de posición siguen a la transformación completa; las de dispersión solo sienten el factor de escala; las de forma no cambian, salvo el signo de la asimetría si la escala se invierte.

**Definición 1.25 (Puntaje z).** Si \\(s > 0\\), el **puntaje z** (o valor estandarizado) del dato \\(x\_i\\) es

\\[
z\_i = \frac{x\_i - \bar{x}}{s}.
\\]

Por la proposición 1.24 con \\(a = -\bar{x}/s\\) y \\(b = 1/s\\), los puntajes \\(z\\) tienen media 0 y desviación estándar 1. Un puntaje \\(z\_i = 2\\) indica que \\(x\_i\\) está dos desviaciones estándar por encima de la media, sea cual sea la unidad original; por eso permiten comparar observaciones de variables distintas.

**Ejemplo 1.26.** Una estudiante obtiene 82 en un examen de Probabilidad (media del grupo 70, desviación estándar 8) y 74 en uno de Cálculo (media 60, desviación estándar 7). Sus puntajes son \\(z = (82 - 70)/8 = 1.5\\) y \\(z = (74 - 60)/7 = 2.0\\). En términos relativos al grupo, su desempeño en Cálculo es mejor, aunque la calificación sea menor.

Conviene no confundir el puntaje \\(z\\) con la estandarización \\(Z = (X - \mu)/\sigma\\) de una variable aleatoria. Esta última usa los parámetros de la población; el puntaje \\(z\\) usa estadísticos calculados con los mismos datos. La diferencia entre dividir por \\(\sigma\\) y dividir por \\(S\\) es justamente la que separa la distribución normal estándar de la \\(t\\) de Student (sección 2.2).
