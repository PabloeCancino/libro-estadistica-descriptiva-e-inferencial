# 6.3 Verificación de supuestos

Casi todos los procedimientos de las unidades 4 y 5 se dedujeron bajo un modelo: muestras independientes, poblaciones normales y, en algunos casos, varianzas iguales. Antes de aplicar uno de ellos conviene revisar si los datos son compatibles con ese modelo. La revisión tiene dos herramientas complementarias, una gráfica y una formal, y ninguna sustituye al conocimiento de cómo se obtuvieron los datos.

## 6.3.1 Gráfico cuantil-cuantil y prueba de Shapiro-Wilk

### El gráfico cuantil-cuantil

Sea \\(x\_{(1)} \le \dots \le x\_{(n)}\\) la muestra ordenada. Por la proposición 2.24, si los datos provienen de una distribución continua \\(F\\), el valor \\(F(X\_{(k)})\\) tiene esperanza \\(k/(n+1)\\); es decir, \\(x\_{(k)}\\) ocupa aproximadamente el lugar del cuantil \\(Q\_X\big(k/(n+1)\big)\\).

**Definición 6.12.** Sea \\(F\_0\\) una distribución continua de referencia con función cuantil \\(Q\_0\\). El **gráfico cuantil-cuantil** (gráfico QQ) de la muestra contra \\(F\_0\\) es el diagrama de dispersión de los puntos

\\[
\big(Q\_0(p\_k),\\; x\_{(k)}\big), \qquad k = 1, \dots, n,
\\]

donde \\(p\_k\\) son las **posiciones de graficación**. Las más usadas son \\(p\_k = k/(n+1)\\) y \\(p\_k = (k - 0.5)/n\\); para el caso normal, SciPy usa una aproximación de las medianas de los estadísticos de orden.

La utilidad del gráfico descansa en que no hace falta conocer los parámetros de localización y escala.

**Proposición 6.13.** Si \\(X = \mu + \sigma Z\\) con \\(\sigma > 0\\) y \\(Z \sim F\_0\\), entonces \\(Q\_X(p) = \mu + \sigma\\, Q\_0(p)\\) para todo \\(p \in (0,1)\\).

*Demostración.* \\(F\_X(x) = F\_0\big((x - \mu)/\sigma\big)\\), de modo que \\(F\_X(x) \ge p\\) si y solo si \\((x-\mu)/\sigma \ge Q\_0(p)\\), es decir, \\(x \ge \mu + \sigma Q\_0(p)\\). El ínfimo de esos \\(x\\) es \\(\mu + \sigma Q\_0(p)\\). \\(\blacksquare\\)

En consecuencia, si los datos provienen de alguna distribución normal, el gráfico QQ contra \\(\mathcal{N}(0,1)\\) se acerca a una recta de ordenada al origen \\(\mu\\) y pendiente \\(\sigma\\), cualesquiera que sean estos valores. Las desviaciones sistemáticas de la recta tienen una lectura característica:

| Forma del gráfico | Interpretación |
|---|---|
| Puntos cerca de una recta | compatible con normalidad |
| Forma de S invertida: extremos más alejados que la recta | colas más pesadas que la normal |
| Forma de S: extremos más cerca del centro que la recta | colas más ligeras que la normal |
| Curvatura convexa (forma de U) | asimetría positiva |
| Curvatura cóncava | asimetría negativa |
| Uno o dos puntos aislados en un extremo | posibles valores atípicos |

La Figura 6.1 dibuja cada forma de la tabla con cuantiles teóricos, sin la variabilidad de una muestra. Es la referencia con la que se comparan los gráficos de datos reales y los de la práctica 6.4.

<figure class="figura">
<img src="../img/unidad6/qq-formas.svg" alt="Seis gráficos QQ contra la normal estándar, cada uno con una recta discontinua por los cuartiles. Normal: puntos sobre la recta. t con 3 grados de libertad: extremos más alejados que la recta, forma de S invertida. Uniforme: extremos más cerca del centro, forma de S. Ji cuadrada con 3 grados: curva convexa. Ji cuadrada negativa: curva cóncava. Normal con un atípico: puntos sobre la recta salvo el último, muy arriba." width="780">
<figcaption><strong>Figura 6.1.</strong> Formas típicas del gráfico QQ normal, calculadas con los cuantiles exactos de cada distribución en las posiciones \(p_k = (k - 0.5)/40\). La recta discontinua pasa por los cuartiles. Generada con <code>graficas/u6_qq_formas.py</code>.</figcaption>
</figure>

Con muestras pequeñas, incluso datos normales producen gráficos con cierta ondulación. Por eso conviene educar el ojo comparando el gráfico observado con gráficos de muestras normales simuladas del mismo tamaño (práctica 6.4 del laboratorio).

### La prueba de Shapiro-Wilk

El gráfico QQ sugiere medir qué tan bien se ajusta una recta a los puntos. Sean \\(m\_k = \mathbb{E}[Z\_{(k)}]\\) los valores esperados de los estadísticos de orden de una muestra \\(\mathcal{N}(0,1)\\) de tamaño \\(n\\), y \\(V\\) su matriz de covarianzas.

**Definición 6.14.** El **estadístico de Shapiro-Wilk** es

\\[
W = \frac{\Big(\sum\_{k=1}^n a\_k\\, x\_{(k)}\Big)^2}{\sum\_{i=1}^n (x\_i - \bar{x})^2},
\qquad
\mathbf{a} = \frac{V^{-1}\mathbf{m}}{\lVert V^{-1}\mathbf{m}\rVert} .
\\]

El numerador es, salvo un factor, el cuadrado del estimador de mínimos cuadrados generalizados de \\(\sigma\\) en el modelo \\(x\_{(k)} \approx \mu + \sigma m\_k\\); el denominador es \\((n-1)s^2\\). Así, \\(W\\) compara dos estimadores de la varianza: uno que solo es bueno si la población es normal y otro que vale para cualquier población.

**Proposición 6.15.** Si los datos no son todos iguales, \\(0 \le W \le 1\\), y \\(W\\) no cambia si los datos se transforman en \\(a + b x\_i\\) con \\(b > 0\\).

*Demostración.* Por la simetría de la normal, \\(m\_{n+1-k} = -m\_k\\), de donde \\(\sum\_k a\_k = 0\\); además \\(\sum\_k a\_k^2 = 1\\) por construcción. Entonces \\(\sum\_k a\_k x\_{(k)} = \sum\_k a\_k (x\_{(k)} - \bar{x})\\) y, por la desigualdad de Cauchy-Schwarz,

\\[
\Big(\sum\_k a\_k (x\_{(k)} - \bar{x})\Big)^2 \le \sum\_k a\_k^2 \sum\_k (x\_{(k)} - \bar{x})^2 = \sum\_i (x\_i - \bar{x})^2 .
\\]

La invariancia se sigue de que el numerador y el denominador se multiplican por \\(b^2\\) y de que \\(\sum\_k a\_k = 0\\) elimina la constante \\(a\\). \\(\blacksquare\\)

Valores de \\(W\\) cercanos a 1 indican buen ajuste a la normal; la prueba rechaza la normalidad cuando \\(W\\) es pequeño. La distribución de \\(W\\) bajo \\(H\_0\\) no tiene forma cerrada, pero no depende de \\(\mu\\) ni de \\(\sigma\\) (por la proposición 6.15), y los valores p se obtienen con aproximaciones numéricas (Royston, 1995), que es lo que hace `stats.shapiro`.

**Ejemplo 6.16.** Para los tiempos de secado del ejemplo 6.11 se obtiene \\(W = 0.952\\) (valor p \\(0.75\\)) en la pintura A y \\(W = 0.976\\) (valor p \\(0.93\\)) en la pintura B. Los datos no contradicen la normalidad, y la prueba de Welch del ejemplo 6.11 es razonable. Con siete y seis observaciones, sin embargo, esta conclusión es débil, como se explica a continuación.

### Uso responsable de las pruebas de normalidad

Una prueba de normalidad es una prueba de hipótesis como cualquier otra, y su resultado depende del tamaño de muestra.

- **Con muestras pequeñas tiene poca potencia.** En simulaciones con datos de una \\(t\\) con 5 grados de libertad, la prueba de Shapiro-Wilk de nivel 0.05 rechaza en cerca de 11 % de las muestras de tamaño 10 y en cerca de 25 % de las de tamaño 30. No rechazar no prueba la normalidad.
- **Con muestras grandes rechaza por desviaciones sin importancia.** Con \\(n = 1000\\) la misma prueba rechaza casi siempre, aunque el teorema del límite central (sección 2.4) hace que, para ese tamaño, la prueba \\(t\\) para la media sea muy confiable.

Por estas razones, la prueba no debe usarse como un filtro mecánico que decide entre un procedimiento paramétrico y uno no paramétrico. Es preferible combinar el gráfico QQ, el conocimiento de la variable (¿es acotada?, ¿es un conteo?, ¿es un tiempo de espera?) y la robustez del procedimiento que se piensa aplicar: los intervalos y pruebas para medias toleran bien desviaciones moderadas de la normalidad, mientras que los procedimientos para varianzas de la sección 4.2.2 no las toleran.

### Otros supuestos

**Independencia.** Es el supuesto más importante y el que menos se puede verificar con los datos mismos; depende del diseño de la recolección (sección 1.4). Cuando hay un orden temporal, un gráfico de los datos contra el orden de observación puede revelar tendencias o rachas.

**Igualdad de varianzas.** La prueba \\(t\\) combinada supone \\(\sigma\_1^2 = \sigma\_2^2\\). La prueba \\(F\\) de la sección 5.3.2 es muy sensible a la falta de normalidad, de modo que para revisar este supuesto se prefiere la **prueba de Levene**, que aplica un análisis de varianza a las desviaciones absolutas \\(\lvert x\_{ij} - \tilde{x}\_i \rvert\\) respecto a la mediana de cada grupo (`stats.levene`). Para el ejemplo 6.11 da valor p \\(0.35\\). En la práctica, cuando hay duda, la prueba de Welch evita depender de este supuesto.
