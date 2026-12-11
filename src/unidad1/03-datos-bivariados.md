# 1.3 Datos bivariados

Cuando en cada unidad se miden dos variables cuantitativas, los datos son pares \\((x\_1, y\_1), \dots, (x\_n, y\_n)\\). Interesa saber si los valores de una variable tienden a acompañar a ciertos valores de la otra.

---

## 1.3.1 Diagramas de dispersión

El **diagrama de dispersión** representa cada par como un punto del plano. Es la primera herramienta y la más informativa. En él se observan:

1. la **dirección** de la asociación: positiva si los valores altos de \\(x\\) acompañan a valores altos de \\(y\\), negativa en el caso contrario;
2. la **forma**: lineal, curva, en grupos separados;
3. la **intensidad**: qué tan cerca están los puntos de una curva;
4. los puntos que se apartan del patrón general.

Cuando una de las variables se considera explicativa y la otra respuesta, se coloca la explicativa en el eje horizontal. La distinción no implica causalidad; solo indica el papel que cada variable tendrá en el modelo de regresión de la Unidad 7.

**Ejemplo 1.27 (El cuarteto de Anscombe).** Anscombe (1973) construyó cuatro conjuntos de once pares con los mismos resúmenes numéricos: en los cuatro, \\(\bar{x} = 9\\), \\(s\_x^2 = 11\\), \\(\bar{y} \approx 7.50\\), \\(s\_y^2 \approx 4.12\\), coeficiente de correlación \\(r \approx 0.816\\) y recta de mínimos cuadrados \\(y \approx 3.00 + 0.500\\,x\\). Sus diagramas de dispersión son, sin embargo, completamente distintos: el primero muestra una nube lineal con ruido; el segundo, una curva perfecta; el tercero, diez puntos prácticamente alineados (salvo el redondeo a dos decimales) y un punto atípico; el cuarto, una columna vertical de diez puntos y un punto aislado que determina por sí solo la pendiente. Los datos se dan en el laboratorio de la unidad. La lección es permanente: ningún resumen numérico sustituye a la gráfica.

La Figura 1.4 muestra los cuatro diagramas con su recta común.

<figure class="figura">
<img src="../img/unidad1/anscombe.svg" alt="Cuatro diagramas de dispersión con la misma recta y aproximadamente igual a 3 más 0.5 x. I: nube lineal con ruido. II: los puntos siguen una parábola. III: diez puntos sobre una recta de menor pendiente y un punto muy arriba. IV: diez puntos en la vertical x = 8 y un punto aislado en x = 19 que fija la pendiente. En los cuatro r = 0.816 o 0.817." width="820">
<figcaption><strong>Figura 1.4.</strong> El cuarteto de Anscombe (1973). Los cuatro conjuntos tienen las mismas medias, varianzas, correlación y recta de mínimos cuadrados. Generada con <code>graficas/u1_anscombe.py</code>.</figcaption>
</figure>

---

## 1.3.2 Coeficiente de correlación y sus propiedades

**Definición 1.28 (Covarianza y correlación muestrales).** La **covarianza muestral** de los pares \\((x\_i, y\_i)\\) es

\\[
s\_{xy} = \frac{1}{n-1}\sum\_{i=1}^n (x\_i - \bar{x})(y\_i - \bar{y}),
\\]

y, si \\(s\_x > 0\\) y \\(s\_y > 0\\), el **coeficiente de correlación (de Pearson)** es

\\[
r = \frac{s\_{xy}}{s\_x\\, s\_y} = \frac{\sum\_{i=1}^n (x\_i - \bar{x})(y\_i - \bar{y})}{\sqrt{\sum\_{i=1}^n (x\_i - \bar{x})^2}\\,\sqrt{\sum\_{i=1}^n (y\_i - \bar{y})^2}} .
\\]

El signo de cada producto \\((x\_i - \bar{x})(y\_i - \bar{y})\\) es positivo si el punto está en el cuadrante superior derecho o inferior izquierdo respecto a \\((\bar{x}, \bar{y})\\), y negativo en los otros dos. La covarianza resume cuál de los dos pares de cuadrantes predomina. Dividiendo por \\(n - 1\\) en numerador y denominador se obtiene una expresión útil en términos de puntajes \\(z\\):

\\[
r = \frac{1}{n-1}\sum\_{i=1}^n z\_{x,i}\\, z\_{y,i}, \qquad z\_{x,i} = \frac{x\_i - \bar{x}}{s\_x}, \quad z\_{y,i} = \frac{y\_i - \bar{y}}{s\_y}.
\\]

\\(r\\) es la versión muestral del coeficiente de correlación \\(\rho(X, Y)\\) del libro de Probabilidad; de hecho, es exactamente \\(\rho\\) calculado con la distribución empírica de los pares. Sus propiedades son las mismas, y la demostración es la misma.

**Teorema 1.29 (Propiedades de \\(r\\)).**

1. \\(-1 \le r \le 1\\).
2. \\(|r| = 1\\) si y solo si todos los puntos están sobre una recta no horizontal ni vertical: existen \\(a\\) y \\(b \ne 0\\) tales que \\(y\_i = a + b x\_i\\) para todo \\(i\\). En ese caso, el signo de \\(r\\) es el de \\(b\\).
3. Si \\(u\_i = a + b x\_i\\) y \\(v\_i = c + d y\_i\\) con \\(bd \ne 0\\), entonces \\(r\_{uv} = \operatorname{sgn}(bd)\\, r\_{xy}\\).
4. \\(r\_{xy} = r\_{yx}\\).

*Demostración.* Sean \\(\mathbf{u} = (x\_1 - \bar{x}, \dots, x\_n - \bar{x})\\) y \\(\mathbf{v} = (y\_1 - \bar{y}, \dots, y\_n - \bar{y})\\) en \\(\mathbb{R}^n\\). Entonces \\(r = \langle \mathbf{u}, \mathbf{v} \rangle / (\\|\mathbf{u}\\|\\,\\|\mathbf{v}\\|)\\) es el coseno del ángulo entre ambos vectores.

(1) Por la desigualdad de Cauchy-Schwarz, \\(|\langle \mathbf{u}, \mathbf{v} \rangle| \le \\|\mathbf{u}\\|\\,\\|\mathbf{v}\\|\\).

(2) La igualdad en Cauchy-Schwarz ocurre si y solo si \\(\mathbf{v} = b\\,\mathbf{u}\\) para algún escalar \\(b\\), que es distinto de cero porque \\(\mathbf{v} \ne \mathbf{0}\\). Esto significa \\(y\_i - \bar{y} = b(x\_i - \bar{x})\\), es decir, \\(y\_i = a + b x\_i\\) con \\(a = \bar{y} - b\bar{x}\\). Entonces \\(\langle \mathbf{u}, \mathbf{v} \rangle = b\\|\mathbf{u}\\|^2\\) tiene el signo de \\(b\\). El recíproco es inmediato.

(3) Por la proposición 1.24, \\(u\_i - \bar{u} = b(x\_i - \bar{x})\\), \\(v\_i - \bar{v} = d(y\_i - \bar{y})\\), \\(s\_u = |b| s\_x\\) y \\(s\_v = |d| s\_y\\). Sustituyendo, \\(r\_{uv} = bd\\, s\_{xy}/(|b||d|\\, s\_x s\_y)\\).

(4) Es evidente por la simetría de la fórmula. \\(\blacksquare\\)

La propiedad (3) dice que \\(r\\) no tiene unidades y no depende de la escala de medición: la correlación entre estatura y peso es la misma en centímetros y kilogramos que en pulgadas y libras.

### Lo que la correlación no mide

Tres advertencias acompañan siempre al coeficiente de correlación.

**\\(r\\) mide solo asociación lineal.** Si \\(x\_i = -2, -1, 0, 1, 2\\) y \\(y\_i = x\_i^2\\), la relación es exacta y, sin embargo, \\(\sum (x\_i - \bar{x})(y\_i - \bar{y}) = \sum x\_i^3 - \bar{y}\sum x\_i = 0\\), de modo que \\(r = 0\\). Correlación nula no significa independencia, igual que en el caso de variables aleatorias.

**\\(r\\) no es resistente.** Un solo punto alejado puede crear o destruir una correlación fuerte, como muestran los conjuntos tercero y cuarto del cuarteto de Anscombe. Cuando hay valores atípicos conviene calcular también el **coeficiente de Spearman**, que es el coeficiente de Pearson calculado sobre los rangos de los datos y depende solo del orden.

**Correlación no implica causalidad.** Dos variables pueden estar correlacionadas porque ambas dependen de una tercera, como en el ejemplo 1.8, o por mera coincidencia en series que crecen con el tiempo. Solo un diseño experimental (sección 1.4) permite atribuir una relación a una causa.

<div class="trampa">

**Concluir sin mirar la gráfica.** Un valor de \\(r\\) cercano a cero suele leerse como «no hay relación», y uno alto como «la relación es lineal». La Figura 1.5 muestra por qué ninguna de las dos lecturas es segura. A la izquierda están los pares de la primera advertencia: \\(y\\) es función exacta de \\(x\\) y, aun así, \\(r = 0\\). A la derecha, dos grupos con relación negativa dentro de cada uno producen, al juntarlos, una correlación de 0.80; la variable que separa a los grupos cumple el papel de la tercera variable del ejemplo 1.8.

<figure class="figura">
<img src="../img/unidad1/trampa-correlacion.svg" alt="Izquierda: cinco puntos sobre la parábola y igual a x al cuadrado, con x de −2 a 2; el coeficiente de correlación es 0. Derecha: dos nubes de 25 puntos; en cada una los puntos bajan de izquierda a derecha (r de −0.82 y −0.79), pero la segunda nube está arriba y a la derecha de la primera, y la recta ajustada a todos sube, con r = 0.80." width="720">
<figcaption><strong>Figura 1.5.</strong> Izquierda: \(y = x^2\) con \(x = -2, \dots, 2\). Derecha: datos simulados (semilla 244) de dos grupos; la recta discontinua se ajusta a los 50 puntos juntos. Generada con <code>graficas/u1_trampa_correlacion.py</code>.</figcaption>
</figure>

</div>

**Ejemplo 1.30.** Considérense los pares \\((1, 2), (2, 3), (3, 5), (4, 4), (5, 6)\\). Se tiene \\(\bar{x} = 3\\), \\(\bar{y} = 4\\), y

| \\(x\_i - \bar{x}\\) | \\(-2\\) | \\(-1\\) | \\(0\\) | \\(1\\) | \\(2\\) | Suma |
|---|---|---|---|---|---|---|
| \\(y\_i - \bar{y}\\) | \\(-2\\) | \\(-1\\) | \\(1\\) | \\(0\\) | \\(2\\) | |
| Producto | \\(4\\) | \\(1\\) | \\(0\\) | \\(0\\) | \\(4\\) | \\(9\\) |

Además \\(\sum (x\_i - \bar{x})^2 = 10\\) y \\(\sum (y\_i - \bar{y})^2 = 10\\). Luego \\(r = 9/\sqrt{10 \cdot 10} = 0.9\\): asociación lineal positiva y fuerte.
