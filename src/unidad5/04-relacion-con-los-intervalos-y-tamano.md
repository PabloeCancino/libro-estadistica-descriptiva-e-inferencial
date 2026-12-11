# 5.4 Relación con los intervalos y tamaño de muestra

---

## 5.4.1 Dualidad entre intervalos y pruebas

El intervalo \\(t\\) y la prueba \\(t\\) usan el mismo pivote, y no es casualidad. Cualquier familia de pruebas produce un conjunto de confianza, y recíprocamente.

**Teorema 5.19 (Dualidad).**

1. Supóngase que, para cada \\(\theta\_0 \in \Theta\\), se tiene una prueba de nivel \\(\alpha\\) de \\(H\_0 : \theta = \theta\_0\\) con región de **aceptación** (complemento de la región crítica) \\(A(\theta\_0)\\). Entonces el conjunto

   \\[
C(\mathbf{X}) = \\{\theta\_0 \in \Theta : \mathbf{X} \in A(\theta\_0)\\}
\\]

   es un conjunto de confianza de nivel \\(1-\alpha\\).

2. Recíprocamente, si \\(C(\mathbf{X})\\) es un conjunto de confianza de nivel \\(1-\alpha\\), la prueba que rechaza \\(H\_0 : \theta = \theta\_0\\) cuando \\(\theta\_0 \notin C(\mathbf{X})\\) tiene nivel \\(\alpha\\).

*Demostración.* (1) Para todo \\(\theta\\), \\(\theta \in C(\mathbf{X})\\) si y solo si \\(\mathbf{X} \in A(\theta)\\). Por tanto \\(\mathbb{P}\_\theta(\theta \in C(\mathbf{X})) = \mathbb{P}\_\theta(\mathbf{X} \in A(\theta)) \ge 1 - \alpha\\), porque la prueba de \\(H\_0 : \theta = \theta\\) tiene nivel \\(\alpha\\). (2) \\(\mathbb{P}\_{\theta\_0}(\text{rechazar}) = \mathbb{P}\_{\theta\_0}(\theta\_0 \notin C(\mathbf{X})) \le \alpha\\). \\(\blacksquare\\)

En palabras: **el intervalo de confianza de nivel \\(1-\alpha\\) está formado por los valores del parámetro que una prueba de nivel \\(\alpha\\) no rechazaría**. Una prueba bilateral rechaza \\(H\_0 : \theta = \theta\_0\\) exactamente cuando \\(\theta\_0\\) queda fuera del intervalo correspondiente; las pruebas unilaterales corresponden a cotas de confianza.

Tres consecuencias prácticas:

- El intervalo contiene más información que la decisión de la prueba: dice cuáles valores del parámetro son compatibles con los datos y, por su ancho, cuán precisa es la estimación. Por eso se recomienda reportar intervalos junto con los valores p.
- La dualidad explica de dónde salen algunos intervalos. El de Wilson (sección 4.2.3) es el conjunto de valores \\(p\_0\\) que la prueba de puntaje no rechaza. Invertir la prueba binomial exacta da el intervalo de Clopper-Pearson.
- Para que prueba e intervalo concuerden deben usar el mismo estadístico. El intervalo de Wald para una proporción y la prueba de puntaje pueden discrepar en casos límite, porque estiman el error estándar de manera distinta.

---

## 5.4.2 Tamaño de muestra a partir de la potencia

Un estudio con poca potencia tiene una probabilidad alta de no detectar un efecto que sí existe, y su resultado negativo es poco informativo. El tamaño de muestra se elige para que la prueba tenga una potencia fijada \\(1 - \beta\\) contra la alternativa más pequeña que interesa detectar.

**Media, \\(\sigma\\) conocida, prueba unilateral.** Para \\(H\_0 : \mu = \mu\_0\\) contra \\(H\_1 : \mu > \mu\_0\\), por el ejemplo 5.5 la potencia en \\(\mu\_1 = \mu\_0 + \delta\\) (\\(\delta > 0\\)) es

\\[
\pi(\mu\_1) = 1 - \Phi\Big(z\_\alpha - \frac{\sqrt{n}\\,\delta}{\sigma}\Big).
\\]

Exigir \\(\pi(\mu\_1) \ge 1 - \beta\\) equivale a \\(z\_\alpha - \sqrt{n}\\,\delta/\sigma \le -z\_\beta\\), es decir,

\\[
n \ge \Big(\frac{(z\_\alpha + z\_\beta)\\,\sigma}{\delta}\Big)^2 .
\\]

Para una prueba **bilateral** se sustituye \\(z\_\alpha\\) por \\(z\_{\alpha/2}\\); la fórmula ignora la probabilidad, despreciable, de rechazar en la cola equivocada.

El tamaño depende de \\(\delta\\) solo a través del **tamaño del efecto** estandarizado \\(d = \delta/\sigma\\). Con \\(\alpha = 0.05\\) bilateral y potencia 0.80, \\((z\_{0.025} + z\_{0.20})^2 = (1.960 + 0.842)^2 = 7.85\\), de modo que \\(n \ge 7.85/d^2\\): se necesitan unas 32 observaciones para detectar \\(d = 0.5\\), 197 para \\(d = 0.2\\) y 785 para \\(d = 0.1\\).

**Media, \\(\sigma\\) desconocida.** Para la prueba \\(t\\), la potencia se calcula con la distribución \\(t\\) no central y no tiene fórmula cerrada. La fórmula anterior da una buena aproximación que suele quedarse corta por una o dos observaciones; los programas hacen el cálculo exacto (`statsmodels.stats.power.TTestPower`).

**Dos medias.** Con dos grupos independientes de igual tamaño \\(n\\) por grupo y varianza común \\(\sigma^2\\), \\(\mathrm{Var}(\overline{X} - \overline{Y}) = 2\sigma^2/n\\), y

\\[
n \ge \frac{2\\,(z\_{\alpha/2} + z\_\beta)^2\\,\sigma^2}{\delta^2}\quad \text{por grupo.}
\\]

**Proporción.** Para \\(H\_0 : p = p\_0\\) contra \\(H\_1 : p = p\_1\\) con la prueba de puntaje,

\\[
n \ge \left(\frac{z\_{\alpha/2}\sqrt{p\_0(1-p\_0)} + z\_\beta\sqrt{p\_1(1-p\_1)}}{p\_1 - p\_0}\right)^2 .
\\]

**Ejemplo 5.20.** Un nuevo método de enseñanza se considerará valioso si eleva en 5 puntos la calificación media, cuya desviación estándar es de 12 puntos. Para detectar esa diferencia con una prueba bilateral de nivel 0.05 y potencia 0.90, comparando dos grupos independientes, se necesitan

\\[
n \ge \frac{2\\,(1.960 + 1.282)^2\\,(12)^2}{5^2} = 121.05,
\\]

es decir, 122 estudiantes por grupo. Con potencia 0.80 bastarían 91.

La determinación del tamaño de muestra obliga a precisar, antes de recolectar los datos, qué diferencia es importante en la práctica. Esa pregunta, que la estadística no puede contestar sola, es la que separa la significancia estadística de la relevancia práctica.


<div class="trampa">

**Leer «significativo» como «importante».** La Figura 5.3 compara tres estudios hipotéticos con el planteamiento del ejemplo 5.20. El estudio A, con 5000 alumnos por grupo, detecta una diferencia de un punto con un valor p minúsculo, y todo su intervalo queda lejos de los 5 puntos que harían valioso al método. El estudio B, con 15 alumnos por grupo, no es significativo, pero su intervalo llega a diferencias de casi 15 puntos: no muestra que el método sea inútil, sino que el estudio fue demasiado pequeño para decidir. El estudio C, con el tamaño calculado en el ejemplo, descarta el efecto nulo y ubica la diferencia entre 3 y 9 puntos.

<figure class="figura">
<img src="../img/unidad5/trampa-significancia.svg" alt="Tres intervalos horizontales para la diferencia de calificación media, con una zona sombreada a partir de 5 puntos marcada como diferencias relevantes. Estudio A, 5000 por grupo: intervalo muy corto alrededor de 1, p menor que 0.001. Estudio B, 15 por grupo: intervalo de −2.6 a 14.6, p = 0.17. Estudio C, 122 por grupo: intervalo de 3.0 a 9.0, p menor que 0.001." width="680">
<figcaption><strong>Figura 5.3.</strong> Intervalos de 95 % para la diferencia de medias en tres estudios hipotéticos con \(\sigma = 12\), como en el ejemplo 5.20. La zona sombreada son las diferencias de al menos 5 puntos. Generada con <code>graficas/u5_trampa_significancia.py</code>.</figcaption>
</figure>

</div>