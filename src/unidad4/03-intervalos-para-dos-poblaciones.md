# 4.3 Intervalos para dos poblaciones

Comparar dos tratamientos, dos grupos o dos procesos es probablemente la aplicación más frecuente de la inferencia. El diseño del estudio determina el procedimiento: no es lo mismo medir a dos grupos distintos de unidades que medir dos veces a las mismas unidades.

---

## 4.3.1 Diferencia de medias: muestras independientes y pareadas

### Muestras independientes

Sean \\(X\_1, \dots, X\_{n\_1}\\) una muestra de \\(\mathcal{N}(\mu\_1, \sigma\_1^2)\\) y \\(Y\_1, \dots, Y\_{n\_2}\\) una muestra de \\(\mathcal{N}(\mu\_2, \sigma\_2^2)\\), independientes entre sí. El estimador natural de \\(\mu\_1 - \mu\_2\\) es \\(\overline{X} - \overline{Y}\\), que, por independencia, es normal con

\\[
\mathbb{E}[\overline{X} - \overline{Y}] = \mu\_1 - \mu\_2, \qquad \mathrm{Var}(\overline{X} - \overline{Y}) = \frac{\sigma\_1^2}{n\_1} + \frac{\sigma\_2^2}{n\_2}.
\\]

**Varianzas conocidas.** El pivote \\(\dfrac{(\overline{X} - \overline{Y}) - (\mu\_1 - \mu\_2)}{\sqrt{\sigma\_1^2/n\_1 + \sigma\_2^2/n\_2}} \sim \mathcal{N}(0,1)\\) da el intervalo

\\[
(\overline{X} - \overline{Y}) \pm z\_{\alpha/2}\sqrt{\frac{\sigma\_1^2}{n\_1} + \frac{\sigma\_2^2}{n\_2}} .
\\]

**Varianzas desconocidas pero iguales.** Si \\(\sigma\_1^2 = \sigma\_2^2 = \sigma^2\\), la varianza común se estima con la **varianza combinada**

\\[
S\_p^2 = \frac{(n\_1 - 1)S\_1^2 + (n\_2 - 1)S\_2^2}{n\_1 + n\_2 - 2},
\\]

y por el ejercicio 12 de la Unidad 2, \\(\dfrac{(\overline{X} - \overline{Y}) - (\mu\_1 - \mu\_2)}{S\_p\sqrt{1/n\_1 + 1/n\_2}} \sim t\_{n\_1 + n\_2 - 2}\\). El intervalo es

\\[
(\overline{X} - \overline{Y}) \pm t\_{\alpha/2,\\,n\_1+n\_2-2}\\; S\_p\sqrt{\frac{1}{n\_1} + \frac{1}{n\_2}} .
\\]

**Varianzas desconocidas y distintas.** Sin el supuesto de igualdad no existe un pivote exacto sencillo (es el **problema de Behrens-Fisher**). La solución estándar es la aproximación de Welch: el estadístico

\\[
T\_W = \frac{(\overline{X} - \overline{Y}) - (\mu\_1 - \mu\_2)}{\sqrt{S\_1^2/n\_1 + S\_2^2/n\_2}}
\\]

tiene distribución aproximadamente \\(t\_\nu\\) con

\\[
\nu = \frac{\big(S\_1^2/n\_1 + S\_2^2/n\_2\big)^2}{\dfrac{(S\_1^2/n\_1)^2}{n\_1 - 1} + \dfrac{(S\_2^2/n\_2)^2}{n\_2 - 1}},
\\]

valor que se obtiene igualando los dos primeros momentos del denominador con los de una ji cuadrada escalada (aproximación de Satterthwaite). El intervalo es \\((\overline{X} - \overline{Y}) \pm t\_{\alpha/2,\nu}\sqrt{S\_1^2/n\_1 + S\_2^2/n\_2}\\).

**¿Combinado o de Welch?** El intervalo combinado es exacto cuando las varianzas son iguales, pero su nivel real puede alejarse mucho del nominal si no lo son y los tamaños de muestra son distintos (el laboratorio lo muestra). El de Welch pierde muy poco cuando las varianzas son iguales y es mucho más seguro cuando no lo son. Por eso hoy se recomienda usar el de Welch por omisión. No conviene decidir con una prueba previa de igualdad de varianzas: la prueba \\(F\\) es poco potente y muy sensible a la falta de normalidad.

### Muestras pareadas

En un **diseño pareado** cada unidad se mide dos veces (antes y después de un tratamiento), o las unidades se agrupan en parejas homogéneas (gemelos, parcelas contiguas) y cada miembro recibe una condición distinta. Las observaciones \\((X\_i, Y\_i)\\) de un mismo par están correlacionadas, y los procedimientos para muestras independientes no son válidos.

La solución es trabajar con las **diferencias** \\(D\_i = X\_i - Y\_i\\), que son independientes entre pares. Si \\(D\_1, \dots, D\_n\\) es una muestra de \\(\mathcal{N}(\mu\_D, \sigma\_D^2)\\) con \\(\mu\_D = \mu\_1 - \mu\_2\\), el intervalo para \\(\mu\_D\\) es el intervalo \\(t\\) de una muestra:

\\[
\overline{D} \pm t\_{\alpha/2,\\,n-1}\\,\frac{S\_D}{\sqrt{n}} .
\\]

El emparejamiento es una aplicación del principio de bloqueo (sección 1.4.2). Su ventaja se ve en la varianza:

\\[
\mathrm{Var}(X\_i - Y\_i) = \sigma\_1^2 + \sigma\_2^2 - 2\\,\mathrm{Cov}(X\_i, Y\_i).
\\]

Si las mediciones de un mismo par están correlacionadas positivamente, como suele ocurrir, la varianza de las diferencias es menor que la que tendría la diferencia de dos observaciones independientes, y el intervalo es más corto.

**Ejemplo 4.10.** Se mide el tiempo de reacción (en milisegundos) de 6 estudiantes antes y después de una noche sin dormir (datos ilustrativos):

| Estudiante | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Después | 298 | 312 | 265 | 341 | 289 | 305 |
| Antes | 276 | 301 | 250 | 318 | 280 | 284 |
| Diferencia | 22 | 11 | 15 | 23 | 9 | 21 |

Se obtiene \\(\bar{d} = 16.83\\) y \\(s\_D = 6.01\\). Con \\(t\_{0.025,5} = 2.571\\), el intervalo de 95 % para el aumento medio es \\(16.83 \pm 6.31 = [10.52,\ 23.14]\\) ms. Si se ignorara el emparejamiento y se tratara a las dos columnas como muestras independientes, el intervalo de Welch sería \\([-14.3,\ 48.0]\\), que incluye el cero: la variabilidad entre estudiantes, que el emparejamiento elimina, ocultaría el efecto.

<div class="trampa">

**Ignorar el emparejamiento.** El final del ejemplo 4.10 lo dice con números y la Figura 4.2 lo muestra. Las seis líneas suben: cada estudiante tarda más después de la noche sin dormir. Pero los estudiantes difieren mucho entre sí, de 250 a 318 ms antes de la desvelada. El análisis pareado trabaja con las seis diferencias y deja fuera esa variación; el de muestras independientes la conserva en el error estándar, y su intervalo incluye el cero.

<figure class="figura">
<img src="../img/unidad4/trampa-pareadas.svg" alt="Izquierda: seis segmentos, uno por estudiante, que unen su tiempo antes (entre 250 y 318 ms) con su tiempo después (entre 265 y 341 ms); los seis suben. Derecha: dos intervalos para el aumento medio; el pareado, de 10.5 a 23.1, queda a la derecha del cero; el de Welch, de −14.3 a 48.0, cruza el cero." width="720">
<figcaption><strong>Figura 4.2.</strong> Datos del ejemplo 4.10. Izquierda: tiempo de reacción de cada estudiante antes y después. Derecha: intervalos de 95 % para el aumento medio con el análisis pareado y tratando las columnas como muestras independientes (Welch). Generada con <code>graficas/u4_trampa_pareadas.py</code>.</figcaption>
</figure>

</div>

---

## 4.3.2 Cociente de varianzas

Con dos muestras normales independientes, el corolario 2.17 da el pivote

\\[
\frac{S\_1^2/\sigma\_1^2}{S\_2^2/\sigma\_2^2} \sim F\_{n\_1-1,\\,n\_2-1}.
\\]

**Proposición 4.11.** Un intervalo de confianza de nivel \\(1-\alpha\\) para \\(\sigma\_1^2/\sigma\_2^2\\) es

\\[
\left[\frac{S\_1^2}{S\_2^2}\cdot\frac{1}{F\_{\alpha/2,\\,n\_1-1,\\,n\_2-1}},\ \ \frac{S\_1^2}{S\_2^2}\cdot F\_{\alpha/2,\\,n\_2-1,\\,n\_1-1}\right].
\\]

*Demostración.* \\(1 - \alpha = \mathbb{P}\Big(F\_{1-\alpha/2,n\_1-1,n\_2-1} \le \dfrac{S\_1^2\sigma\_2^2}{S\_2^2\sigma\_1^2} \le F\_{\alpha/2,n\_1-1,n\_2-1}\Big)\\). Al despejar \\(\sigma\_1^2/\sigma\_2^2\\) se obtiene el intervalo con extremo superior \\(\dfrac{S\_1^2}{S\_2^2}\cdot\dfrac{1}{F\_{1-\alpha/2,n\_1-1,n\_2-1}}\\), y por la proposición 2.13 (4), \\(1/F\_{1-\alpha/2,n\_1-1,n\_2-1} = F\_{\alpha/2,n\_2-1,n\_1-1}\\). \\(\blacksquare\\)

Como el intervalo para una varianza, este procedimiento es muy sensible a la falta de normalidad.

---

## 4.3.3 Diferencia de proporciones

Sean \\(\hat{p}\_1\\) y \\(\hat{p}\_2\\) las proporciones de éxito en dos muestras independientes de tamaños \\(n\_1\\) y \\(n\_2\\). Por el teorema central del límite y Slutsky, el intervalo de Wald de nivel aproximado \\(1-\alpha\\) para \\(p\_1 - p\_2\\) es

\\[
(\hat{p}\_1 - \hat{p}\_2) \pm z\_{\alpha/2}\sqrt{\frac{\hat{p}\_1(1-\hat{p}\_1)}{n\_1} + \frac{\hat{p}\_2(1-\hat{p}\_2)}{n\_2}} .
\\]

Tiene los mismos defectos que el de Wald para una proporción cuando las proporciones son extremas o las muestras pequeñas. Una corrección sencilla y eficaz, en el espíritu de Agresti-Coull, es sumar un éxito y un fracaso a cada muestra antes de calcularlo (Agresti y Caffo, 2000).

**Ejemplo 4.12.** Con los datos de Charig y colaboradores (ejemplo 1.8), la diferencia de proporciones de éxito entre los tratamientos A y B en cálculos pequeños es \\(0.931 - 0.867 = 0.064\\), con intervalo de 95 %

\\[
0.064 \pm 1.96\sqrt{\frac{0.931(0.069)}{87} + \frac{0.867(0.133)}{270}} = [-0.003,\ 0.131].
\\]

El intervalo apenas incluye al cero. Conviene recordar que el estudio fue observacional: el intervalo cuantifica la incertidumbre por muestreo, pero no corrige la posible confusión con otras variables.
