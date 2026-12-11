# 7.1 Regresión lineal simple

En la sección 1.3 se describió la relación entre dos variables cuantitativas con el diagrama de dispersión y el coeficiente de correlación. Ahora se propone un modelo probabilístico para esa relación: una variable \\(x\\), llamada **explicativa**, cuyos valores se consideran fijos o conocidos, y una variable **respuesta** \\(Y\\) cuya media depende linealmente de \\(x\\). El modelo permite estimar la relación, medir su incertidumbre y predecir nuevas observaciones con las herramientas de las unidades 3, 4 y 5.

## 7.1.1 Mínimos cuadrados y supuestos del modelo

**Definición 7.1 (Modelo lineal simple).** Sean \\(x\_1, \dots, x\_n\\) números conocidos, no todos iguales. El **modelo de regresión lineal simple** supone que las respuestas son variables aleatorias

\\[
Y\_i = \beta\_0 + \beta\_1 x\_i + \varepsilon\_i, \qquad i = 1, \dots, n,
\\]

donde \\(\beta\_0\\), \\(\beta\_1\\) y \\(\sigma^2 > 0\\) son parámetros desconocidos y los errores \\(\varepsilon\_i\\) cumplen:

1. \\(\mathbb{E}[\varepsilon\_i] = 0\\) (la media de \\(Y\\) es lineal en \\(x\\));
2. \\(\mathrm{Var}(\varepsilon\_i) = \sigma^2\\) para toda \\(i\\) (**homocedasticidad**);
3. \\(\mathrm{Cov}(\varepsilon\_i, \varepsilon\_j) = 0\\) para \\(i \ne j\\);
4. (para la inferencia exacta) \\(\varepsilon\_1, \dots, \varepsilon\_n\\) son iid \\(\mathcal{N}(0, \sigma^2)\\).

Los supuestos (1) a (3) bastan para las propiedades de esta sección y la siguiente; el supuesto (4), que los incluye a todos, se necesita para las distribuciones de la sección 7.1.3. La función \\(\mu(x) = \beta\_0 + \beta\_1 x\\) se llama **recta de regresión**: \\(\beta\_1\\) es el cambio en la respuesta media por cada unidad de aumento en \\(x\\).

Conviene fijar la notación

\\[
S\_{xx} = \sum\_{i=1}^n (x\_i - \bar{x})^2, \qquad S\_{xY} = \sum\_{i=1}^n (x\_i - \bar{x})(Y\_i - \overline{Y}), \qquad S\_{YY} = \sum\_{i=1}^n (Y\_i - \overline{Y})^2 .
\\]

La hipótesis de que las \\(x\_i\\) no son todas iguales equivale a \\(S\_{xx} > 0\\).

**Proposición 7.2 (Estimadores de mínimos cuadrados).** La función \\(Q(b\_0, b\_1) = \sum\_{i=1}^n (Y\_i - b\_0 - b\_1 x\_i)^2\\) alcanza su mínimo en un único punto \\((\hat{\beta}\_0, \hat{\beta}\_1)\\), dado por

\\[
\hat{\beta}\_1 = \frac{S\_{xY}}{S\_{xx}}, \qquad \hat{\beta}\_0 = \overline{Y} - \hat{\beta}\_1 \bar{x} .
\\]

*Demostración.* Para \\(b\_1\\) fijo, \\(Q\\) es una función cuadrática de \\(b\_0\\) que se minimiza en \\(b\_0 = \overline{Y} - b\_1\bar{x}\\) (por el teorema 1.14, aplicado a los valores \\(Y\_i - b\_1 x\_i\\)). Al sustituir,

\\[
Q(\overline{Y} - b\_1\bar{x},\\, b\_1) = \sum\_{i=1}^n \big[(Y\_i - \overline{Y}) - b\_1(x\_i - \bar{x})\big]^2 = S\_{YY} - 2b\_1 S\_{xY} + b\_1^2 S\_{xx},
\\]

parábola en \\(b\_1\\) con coeficiente principal \\(S\_{xx} > 0\\), cuyo mínimo único está en \\(b\_1 = S\_{xY}/S\_{xx}\\). \\(\blacksquare\\)

Los **valores ajustados** son \\(\hat{Y}\_i = \hat{\beta}\_0 + \hat{\beta}\_1 x\_i\\) y los **residuos** son \\(e\_i = Y\_i - \hat{Y}\_i\\). Las derivadas parciales de \\(Q\\) igualadas a cero, llamadas **ecuaciones normales**, dicen que

\\[
\sum\_{i=1}^n e\_i = 0, \qquad \sum\_{i=1}^n x\_i e\_i = 0 .
\\]

Es decir, el vector de residuos es ortogonal al vector de unos y al vector de las \\(x\_i\\). Además, \\(\hat{\beta}\_1 = r\\, s\_Y/s\_x\\), donde \\(r\\) es el coeficiente de correlación de la definición 1.28: la pendiente estimada tiene el signo de \\(r\\), y la recta ajustada pasa por el punto \\((\bar{x}, \overline{Y})\\).

**Proposición 7.3.** Bajo el supuesto (4), los estimadores de máxima verosimilitud de \\(\beta\_0\\) y \\(\beta\_1\\) son los de mínimos cuadrados, y el de \\(\sigma^2\\) es \\(\hat{\sigma}^2\_{\mathrm{MV}} = \frac{1}{n}\sum\_{i=1}^n e\_i^2\\).

*Demostración.* La log-verosimilitud es

\\[
\ell(\beta\_0, \beta\_1, \sigma^2) = -\frac{n}{2}\ln(2\pi\sigma^2) - \frac{1}{2\sigma^2}\\, Q(\beta\_0, \beta\_1) .
\\]

Para cada \\(\sigma^2\\), se maximiza minimizando \\(Q\\), lo que da los estimadores de mínimos cuadrados. Con ellos, la maximización en \\(\sigma^2\\) es la misma del ejemplo 3.12 con \\(Q(\hat{\beta}\_0, \hat{\beta}\_1)\\) en lugar de \\(\sum (x\_i - \bar{x})^2\\). \\(\blacksquare\\)

**Ejemplo 7.4.** Se registraron las horas semanales de estudio (\\(x\\)) y la calificación en un examen (\\(y\\)) de diez estudiantes (datos ilustrativos):

| \\(x\\) | 2 | 3 | 4 | 5 | 6 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| \\(y\\) | 58 | 62 | 65 | 70 | 68 | 75 | 78 | 80 | 85 | 88 |

Se tiene \\(\bar{x} = 6\\), \\(\bar{y} = 72.9\\), \\(S\_{xx} = 60\\), \\(S\_{xy} = 227\\) y \\(S\_{yy} = 890.9\\). Entonces \\(\hat{\beta}\_1 = 227/60 = 3.783\\) y \\(\hat{\beta}\_0 = 72.9 - 3.783 \cdot 6 = 50.2\\). Cada hora semanal adicional de estudio se asocia con un aumento estimado de 3.8 puntos en la calificación media. Como los datos son observacionales (sección 1.4.2), la asociación no autoriza una conclusión causal.

La Figura 7.1 muestra la recta ajustada y los residuos \\(e\_i = y\_i - \hat{y}\_i\\) como segmentos verticales; la recta de mínimos cuadrados es la que hace mínima la suma de sus cuadrados. El residuo mayor, \\(-4.90\\), es el del estudiante con 6 horas y calificación 68.

<figure class="figura">
<img src="../img/unidad7/recta-residuos.svg" alt="Diagrama de dispersión de las diez parejas de horas de estudio y calificación con la recta y gorro = 50.2 + 3.783 x. Cada punto se une a la recta con un segmento vertical. El segmento más largo es el del punto (6, 68), con residuo −4.90; en x = 6 hay también un punto en 75, arriba de la recta." width="600">
<figcaption><strong>Figura 7.1.</strong> Recta de mínimos cuadrados del ejemplo 7.4 con los residuos como segmentos verticales. Generada con <code>graficas/u7_regresion.py</code>.</figcaption>
</figure>

## 7.1.2 Teorema de Gauss-Markov

Los estimadores de mínimos cuadrados son **lineales** en las respuestas. Con \\(c\_i = (x\_i - \bar{x})/S\_{xx}\\), y usando \\(\sum\_i (x\_i - \bar{x}) = 0\\),

\\[
\hat{\beta}\_1 = \sum\_{i=1}^n c\_i Y\_i, \qquad \hat{\beta}\_0 = \sum\_{i=1}^n \Big(\frac{1}{n} - \bar{x}\\, c\_i\Big) Y\_i .
\\]

Los pesos cumplen \\(\sum\_i c\_i = 0\\), \\(\sum\_i c\_i x\_i = 1\\) y \\(\sum\_i c\_i^2 = 1/S\_{xx}\\).

**Proposición 7.5.** Bajo los supuestos (1) a (3), \\(\hat{\beta}\_0\\) y \\(\hat{\beta}\_1\\) son insesgados y

\\[
\mathrm{Var}(\hat{\beta}\_1) = \frac{\sigma^2}{S\_{xx}}, \qquad
\mathrm{Var}(\hat{\beta}\_0) = \sigma^2\Big(\frac{1}{n} + \frac{\bar{x}^2}{S\_{xx}}\Big), \qquad
\mathrm{Cov}(\hat{\beta}\_0, \hat{\beta}\_1) = -\frac{\sigma^2 \bar{x}}{S\_{xx}} .
\\]

Además, \\(\mathrm{Cov}(\overline{Y}, \hat{\beta}\_1) = 0\\).

*Demostración.* \\(\mathbb{E}[\hat{\beta}\_1] = \sum\_i c\_i(\beta\_0 + \beta\_1 x\_i) = \beta\_0 \sum\_i c\_i + \beta\_1 \sum\_i c\_i x\_i = \beta\_1\\). Como los \\(Y\_i\\) no están correlacionados y tienen varianza \\(\sigma^2\\), \\(\mathrm{Var}(\sum\_i c\_i Y\_i) = \sigma^2 \sum\_i c\_i^2 = \sigma^2/S\_{xx}\\), y \\(\mathrm{Cov}(\overline{Y}, \hat{\beta}\_1) = \sigma^2 \sum\_i c\_i/n = 0\\). Las afirmaciones sobre \\(\hat{\beta}\_0 = \overline{Y} - \bar{x}\hat{\beta}\_1\\) se siguen de estas. \\(\blacksquare\\)

La varianza de la pendiente estimada disminuye cuando \\(S\_{xx}\\) crece: si el investigador puede elegir los valores de \\(x\\), conviene que estén dispersos. El resultado central de la sección compara los estimadores de mínimos cuadrados con todos los estimadores lineales insesgados.

**Teorema 7.6 (Gauss-Markov).** Bajo los supuestos (1) a (3), sea \\(\theta = a\_0\beta\_0 + a\_1\beta\_1\\) con \\(a\_0, a\_1\\) constantes. Entre todos los estimadores de \\(\theta\\) de la forma \\(\sum\_i d\_i Y\_i\\) que son insesgados para todo \\((\beta\_0, \beta\_1)\\), el de varianza mínima es \\(\hat{\theta} = a\_0\hat{\beta}\_0 + a\_1\hat{\beta}\_1\\). Se dice que \\(\hat{\theta}\\) es el **mejor estimador lineal insesgado** (MELI) de \\(\theta\\).

*Demostración.* El estimador \\(\sum\_i d\_i Y\_i\\) tiene esperanza \\(\beta\_0\sum\_i d\_i + \beta\_1 \sum\_i d\_i x\_i\\), de modo que es insesgado para todo \\((\beta\_0, \beta\_1)\\) si y solo si

\\[
\sum\_{i=1}^n d\_i = a\_0, \qquad \sum\_{i=1}^n d\_i x\_i = a\_1 .
\\]

El estimador de mínimos cuadrados es \\(\hat{\theta} = \sum\_i l\_i Y\_i\\) con \\(l\_i = a\_0/n + (a\_1 - a\_0\bar{x})\\,c\_i\\), que cumple ambas condiciones, y \\(l\_i\\) es de la forma \\(\alpha + \gamma(x\_i - \bar{x})\\). Sea \\(\delta\_i = d\_i - l\_i\\). Por las condiciones, \\(\sum\_i \delta\_i = 0\\) y \\(\sum\_i \delta\_i x\_i = 0\\), de donde \\(\sum\_i \delta\_i l\_i = \alpha\sum\_i \delta\_i + \gamma \sum\_i \delta\_i(x\_i - \bar{x}) = 0\\). Entonces

\\[
\mathrm{Var}\Big(\sum\_i d\_i Y\_i\Big) = \sigma^2 \sum\_i (l\_i + \delta\_i)^2 = \sigma^2 \sum\_i l\_i^2 + \sigma^2 \sum\_i \delta\_i^2 \ge \mathrm{Var}(\hat{\theta}),
\\]

con igualdad solo si todos los \\(\delta\_i\\) son cero. \\(\blacksquare\\)

El teorema no requiere normalidad, y esa es su fuerza. También es su límite: solo compara con estimadores lineales. Con errores de colas pesadas, estimadores no lineales (por ejemplo, los que minimizan \\(\sum \lvert e\_i \rvert\\)) pueden ser mucho más eficientes, del mismo modo que la mediana supera a la media en esas poblaciones (sección 3.3.3). Si además se supone normalidad, los estimadores de mínimos cuadrados son de varianza mínima entre todos los insesgados, lineales o no; la demostración usa la suficiencia y queda fuera de este curso.

**Estimación de \\(\sigma^2\\).** La **suma de cuadrados de los residuos** es \\(SCE = \sum\_i e\_i^2\\), y el estimador usual de la varianza es

\\[
S^2 = \frac{SCE}{n - 2} .
\\]

Bajo los supuestos (1) a (3), \\(\mathbb{E}[S^2] = \sigma^2\\) (ejercicio 5). El divisor \\(n - 2\\) refleja las dos restricciones que las ecuaciones normales imponen a los residuos, del mismo modo que el divisor \\(n - 1\\) de la varianza muestral refleja la restricción \\(\sum (X\_i - \overline{X}) = 0\\). Para los datos del ejemplo 7.4, \\(SCE = 32.08\\) y \\(s^2 = 4.010\\), \\(s = 2.003\\).

## 7.1.3 Inferencia sobre los coeficientes y predicción

**Teorema 7.7.** Bajo el supuesto (4):

1. \\(\hat{\beta}\_1 \sim \mathcal{N}\big(\beta\_1, \sigma^2/S\_{xx}\big)\\) y \\(\hat{\beta}\_0 \sim \mathcal{N}\big(\beta\_0, \sigma^2(1/n + \bar{x}^2/S\_{xx})\big)\\);
2. \\((n-2)S^2/\sigma^2 \sim \chi^2\_{n-2}\\);
3. \\(S^2\\) es independiente de \\((\hat{\beta}\_0, \hat{\beta}\_1)\\).

*Demostración.* Es la misma rotación de la demostración del teorema 2.14, con un vector más. Sean \\(\mathbf{u}\_1 = n^{-1/2}(1, \dots, 1)\\) y \\(\mathbf{u}\_2 = S\_{xx}^{-1/2}(x\_1 - \bar{x}, \dots, x\_n - \bar{x})\\), que son ortonormales. Se completan a una base ortonormal \\(\mathbf{u}\_1, \dots, \mathbf{u}\_n\\) de \\(\mathbb{R}^n\\) y se forma la matriz ortogonal \\(A\\) con esos renglones. Sean \\(\mathbf{Z} = \boldsymbol{\varepsilon}/\sigma\\), cuyas componentes son iid \\(\mathcal{N}(0,1)\\), y \\(\mathbf{W} = A\mathbf{Z}\\); por el lema 2.15, las \\(W\_k\\) también son iid \\(\mathcal{N}(0,1)\\).

El vector de medias \\(\boldsymbol{\mu} = (\beta\_0 + \beta\_1 x\_i)\_i\\) pertenece al plano \\(\Pi\\) generado por \\(\mathbf{u}\_1\\) y \\(\mathbf{u}\_2\\). Los valores ajustados están en \\(\Pi\\), y por las ecuaciones normales el vector de residuos es ortogonal a \\(\Pi\\); así, \\(\mathbf{e}\\) es la proyección ortogonal de \\(\mathbf{Y} = \boldsymbol{\mu} + \sigma\mathbf{Z}\\) sobre el complemento de \\(\Pi\\), que es la proyección de \\(\sigma\mathbf{Z}\\). En la base \\(\mathbf{u}\_k\\),

\\[
\mathbf{e} = \sigma\sum\_{k=3}^n W\_k \mathbf{u}\_k, \qquad SCE = \sigma^2 \sum\_{k=3}^n W\_k^2 .
\\]

Por otra parte, \\(\hat{\beta}\_1 = S\_{xx}^{-1/2}\\, \mathbf{u}\_2^\top \mathbf{Y} = \beta\_1 + \sigma S\_{xx}^{-1/2} W\_2\\) y \\(\overline{Y} = n^{-1/2}\\, \mathbf{u}\_1^\top \mathbf{Y} = \beta\_0 + \beta\_1\bar{x} + \sigma n^{-1/2} W\_1\\), de modo que \\((\hat{\beta}\_0, \hat{\beta}\_1)\\) es función de \\((W\_1, W\_2)\\) y \\(S^2\\) lo es de \\((W\_3, \dots, W\_n)\\). Esto prueba (2) y (3) por el teorema 2.8. Para (1), \\(\hat{\beta}\_1\\) es una transformación afín de \\(W\_2\\), y \\(\hat{\beta}\_0 = \overline{Y} - \bar{x}\hat{\beta}\_1\\) es combinación lineal de normales independientes; sus parámetros son los de la proposición 7.5. \\(\blacksquare\\)

Con el razonamiento del corolario 2.16 se obtienen las cantidades pivotales para los coeficientes.

**Corolario 7.8.** Bajo el supuesto (4), con \\(\mathrm{ee}(\hat{\beta}\_1) = S/\sqrt{S\_{xx}}\\) y \\(\mathrm{ee}(\hat{\beta}\_0) = S\sqrt{1/n + \bar{x}^2/S\_{xx}}\\),

\\[
\frac{\hat{\beta}\_1 - \beta\_1}{\mathrm{ee}(\hat{\beta}\_1)} \sim t\_{n-2}, \qquad \frac{\hat{\beta}\_0 - \beta\_0}{\mathrm{ee}(\hat{\beta}\_0)} \sim t\_{n-2} .
\\]

En consecuencia, un intervalo de confianza de nivel \\(1 - \alpha\\) para \\(\beta\_1\\) es \\(\hat{\beta}\_1 \pm t\_{\alpha/2,\\,n-2}\\, \mathrm{ee}(\hat{\beta}\_1)\\), y la prueba de \\(H\_0 : \beta\_1 = 0\\) (la media de \\(Y\\) no depende linealmente de \\(x\\)) rechaza cuando \\(\lvert \hat{\beta}\_1 \rvert / \mathrm{ee}(\hat{\beta}\_1) > t\_{\alpha/2,\\,n-2}\\). Por la dualidad de la sección 5.4, la prueba rechaza al nivel \\(\alpha\\) exactamente cuando el intervalo de nivel \\(1 - \alpha\\) excluye el cero.

**Ejemplo 7.9.** En el ejemplo 7.4, \\(\mathrm{ee}(\hat{\beta}\_1) = 2.003/\sqrt{60} = 0.2585\\). Con \\(t\_{0.025,8} = 2.306\\), el intervalo de 95 % para la pendiente es \\(3.783 \pm 0.596 = [3.19,\\, 4.38]\\). El estadístico para \\(H\_0 : \beta\_1 = 0\\) es \\(t\_{\text{obs}} = 14.63\\), con valor p menor que \\(10^{-6}\\).

### Estimación de la respuesta media y predicción

Sea \\(x\_0\\) un valor de la variable explicativa. Hay dos preguntas distintas:

- ¿Cuál es la **respuesta media** \\(\mu(x\_0) = \beta\_0 + \beta\_1 x\_0\\) de todos los individuos con ese valor?
- ¿Cuál será la respuesta \\(Y\_0 = \mu(x\_0) + \varepsilon\_0\\) de un **nuevo individuo** con ese valor, con \\(\varepsilon\_0\\) independiente de la muestra?

En ambos casos el estimador puntual es \\(\hat{\mu}(x\_0) = \hat{\beta}\_0 + \hat{\beta}\_1 x\_0 = \overline{Y} + \hat{\beta}\_1(x\_0 - \bar{x})\\), pero la incertidumbre es distinta.

**Proposición 7.10.** Bajo el supuesto (4), con \\(h\_0 = \dfrac{1}{n} + \dfrac{(x\_0 - \bar{x})^2}{S\_{xx}}\\):

1. \\(\dfrac{\hat{\mu}(x\_0) - \mu(x\_0)}{S\sqrt{h\_0}} \sim t\_{n-2}\\), y un intervalo de confianza de nivel \\(1-\alpha\\) para \\(\mu(x\_0)\\) es \\(\hat{\mu}(x\_0) \pm t\_{\alpha/2,\\,n-2}\\, S\sqrt{h\_0}\\);
2. \\(\dfrac{Y\_0 - \hat{\mu}(x\_0)}{S\sqrt{1 + h\_0}} \sim t\_{n-2}\\), y el **intervalo de predicción** de nivel \\(1-\alpha\\) para \\(Y\_0\\) es \\(\hat{\mu}(x\_0) \pm t\_{\alpha/2,\\,n-2}\\, S\sqrt{1 + h\_0}\\), en el sentido de que \\(\mathbb{P}(Y\_0 \in \text{intervalo}) = 1 - \alpha\\).

*Demostración.* Por la proposición 7.5, \\(\mathrm{Var}(\hat{\mu}(x\_0)) = \mathrm{Var}(\overline{Y}) + (x\_0 - \bar{x})^2\mathrm{Var}(\hat{\beta}\_1) = \sigma^2 h\_0\\), y \\(\hat{\mu}(x\_0)\\) es normal e independiente de \\(S^2\\) por el teorema 7.7. Para (2), \\(Y\_0 - \hat{\mu}(x\_0)\\) es normal con media cero y varianza \\(\sigma^2 + \sigma^2 h\_0\\), porque \\(Y\_0\\) es independiente de la muestra; también es independiente de \\(S^2\\). En ambos casos se concluye como en el corolario 2.16. \\(\blacksquare\\)

Los dos intervalos son más angostos en \\(x\_0 = \bar{x}\\) y se ensanchan al alejarse de él. Cuando \\(n \to \infty\\), el intervalo para la media se reduce a un punto, mientras que el de predicción tiende a \\(\mu(x\_0) \pm z\_{\alpha/2}\sigma\\): ninguna cantidad de datos elimina la variabilidad del nuevo individuo.

**Ejemplo 7.11.** En el ejemplo 7.4, para \\(x\_0 = 5\\) horas, \\(\hat{\mu}(5) = 69.12\\) y \\(h\_0 = 1/10 + 1/60 = 0.1167\\). El intervalo de 95 % para la calificación media de quienes estudian 5 horas es \\([67.5,\\, 70.7]\\); el intervalo de predicción para un estudiante en particular es \\([64.2,\\, 74.0]\\).

<div class="trampa">

**Extrapolación.** Las fórmulas se pueden evaluar en cualquier \\(x\_0\\), pero el modelo solo se apoyó en datos con \\(x\\) entre 2 y 10. Predecir la calificación de quien estudia 30 horas supone que la relación sigue siendo lineal fuera del rango observado, y nada en los datos respalda ese supuesto. La Figura 7.2 lo hace evidente: prolongada hasta 30 horas, la recta del ejemplo 7.4 predice una calificación de 163.7, muy por encima del máximo posible.

<figure class="figura">
<img src="../img/unidad7/trampa-extrapolacion.svg" alt="Los diez puntos del ejemplo 7.4 entre 2 y 10 horas, en una franja sombreada marcada como rango de los datos. La recta ajustada continúa en línea discontinua hasta 30 horas, cruza la línea de calificación máxima 100 cerca de 13 horas y llega a 163.7 en 30 horas." width="620">
<figcaption><strong>Figura 7.2.</strong> La recta del ejemplo 7.4 prolongada fuera del rango observado de \(x\). Generada con <code>graficas/u7_trampa_extrapolacion.py</code>.</figcaption>
</figure>

</div>

## 7.1.4 Coeficiente de determinación y análisis de residuos

**Proposición 7.12 (Descomposición de la variabilidad).**

\\[
\underbrace{\sum\_{i=1}^n (Y\_i - \overline{Y})^2}\_{SCT} = \underbrace{\sum\_{i=1}^n (\hat{Y}\_i - \overline{Y})^2}\_{SCR} + \underbrace{\sum\_{i=1}^n e\_i^2}\_{SCE},
\\]

y \\(SCR = \hat{\beta}\_1^2 S\_{xx}\\).

*Demostración.* \\(Y\_i - \overline{Y} = (\hat{Y}\_i - \overline{Y}) + e\_i\\), y el término cruzado es \\(\sum\_i (\hat{Y}\_i - \overline{Y}) e\_i = \hat{\beta}\_1 \sum\_i (x\_i - \bar{x}) e\_i = 0\\) por las ecuaciones normales. Además, \\(\hat{Y}\_i - \overline{Y} = \hat{\beta}\_1(x\_i - \bar{x})\\). \\(\blacksquare\\)

\\(SCT\\) es la **suma de cuadrados total**, \\(SCR\\) la **suma de cuadrados de la regresión** y \\(SCE\\) la de los residuos (o del error).

**Definición 7.13.** El **coeficiente de determinación** es \\(R^2 = SCR/SCT = 1 - SCE/SCT\\).

\\(R^2\\) está entre 0 y 1 y es la fracción de la variabilidad de las respuestas que el modelo lineal atribuye a la variable explicativa. En la regresión simple, \\(R^2 = \hat{\beta}\_1^2 S\_{xx}/S\_{YY} = S\_{xY}^2/(S\_{xx}S\_{YY}) = r^2\\). En el ejemplo 7.4, \\(R^2 = 1 - 32.08/890.9 = 0.964\\).

La prueba de \\(H\_0 : \beta\_1 = 0\\) también puede escribirse con la descomposición. Como \\(SCR/\sigma^2 = \big(\hat{\beta}\_1\sqrt{S\_{xx}}/\sigma\big)^2\\), bajo \\(H\_0\\) y el supuesto (4) se tiene \\(SCR/\sigma^2 \sim \chi^2\_1\\), independiente de \\(SCE\\), y

\\[
F = \frac{SCR/1}{SCE/(n-2)} = \bigg(\frac{\hat{\beta}\_1}{\mathrm{ee}(\hat{\beta}\_1)}\bigg)^2 \sim F\_{1,\\,n-2} .
\\]

Esta forma se generaliza al análisis de varianza de la sección 7.2 y a la regresión múltiple.

Un \\(R^2\\) alto no garantiza que el modelo sea adecuado: los cuatro conjuntos del cuarteto de Anscombe (ejemplo 1.27) tienen el mismo \\(R^2 = 0.67\\), y solo en el primero el modelo lineal es razonable.

### Análisis de residuos

Los supuestos del modelo se refieren a los errores \\(\varepsilon\_i\\), que no se observan; se revisan a través de los residuos. Los residuos no tienen la misma varianza: se puede probar (ejercicio 9) que

\\[
\mathrm{Var}(e\_i) = \sigma^2(1 - h\_{ii}), \qquad h\_{ii} = \frac{1}{n} + \frac{(x\_i - \bar{x})^2}{S\_{xx}} .
\\]

El número \\(h\_{ii}\\) se llama **apalancamiento** de la observación \\(i\\); es mayor para los puntos con \\(x\_i\\) lejano de \\(\bar{x}\\), que atraen a la recta hacia sí. Los **residuos estandarizados** \\(r\_i = e\_i/(S\sqrt{1 - h\_{ii}})\\) tienen aproximadamente varianza 1 y sirven para identificar observaciones atípicas: un valor \\(\lvert r\_i \rvert > 3\\) merece revisión.

Las gráficas de diagnóstico usuales son:

| Gráfica | Qué revela |
|---|---|
| Residuos contra valores ajustados (o contra \\(x\\)) | curvatura (falta de linealidad); forma de embudo (varianza no constante); puntos atípicos |
| Residuos contra el orden de observación | dependencia temporal |
| Gráfico QQ normal de los residuos estandarizados | colas pesadas o asimetría (sección 6.3.1) |

Si el modelo es adecuado, la primera gráfica es una banda horizontal sin estructura alrededor del cero. Cuando aparece curvatura, puede convenir transformar alguna de las variables (por ejemplo, con logaritmos) o agregar un término cuadrático, lo que conduce a la regresión múltiple. Cuando aparece un embudo, la transformación logarítmica de la respuesta suele estabilizar la varianza.


La Figura 7.3 es la gráfica de residuos del ejemplo 7.4. No muestra curvatura ni forma de embudo. El residuo estandarizado del estudiante con 6 horas y 68 puntos, \\(-2.58\\), es el único fuera de \\(\pm 2\\) y no llega a 3.

<figure class="figura">
<img src="../img/unidad7/residuos-ajustados.svg" alt="Residuos estandarizados de las diez observaciones contra los valores ajustados, entre 58 y 88. Nueve puntos quedan entre −0.3 y 1.1 sin patrón; uno, con valor ajustado 72.9, está en −2.58, por debajo de la línea discontinua en −2." width="600">
<figcaption><strong>Figura 7.3.</strong> Residuos estandarizados contra valores ajustados en el ejemplo 7.4, con líneas en \(\pm 2\). Generada con <code>graficas/u7_regresion.py</code>.</figcaption>
</figure>