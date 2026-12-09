# 5.2 Pruebas óptimas

Entre todas las pruebas de nivel \\(\alpha\\), ¿cuál tiene la mayor potencia? Para hipótesis simples la respuesta es completa y la da el lema de Neyman-Pearson. Para hipótesis compuestas no siempre existe una prueba óptima, y la razón de verosimilitudes ofrece un método general con buenas propiedades.

---

## 5.2.1 Lema de Neyman-Pearson

**Definición 5.8.** Una prueba de nivel \\(\alpha\\) con función de potencia \\(\pi^\*\\) es **uniformemente más potente (UMP)** de nivel \\(\alpha\\) si, para cualquier otra prueba de nivel \\(\alpha\\) con potencia \\(\pi\\), se cumple \\(\pi^\*(\theta) \ge \pi(\theta)\\) para todo \\(\theta \in \Theta\_1\\).

**Teorema 5.9 (Lema de Neyman-Pearson).** Considérense las hipótesis simples \\(H\_0 : \theta = \theta\_0\\) y \\(H\_1 : \theta = \theta\_1\\), y sean \\(f\_0(\mathbf{x})\\) y \\(f\_1(\mathbf{x})\\) las densidades (o masas) conjuntas de la muestra bajo cada una. Sea \\(k > 0\\) y sea la región

\\[
C^\* = \\{\mathbf{x} : f\_1(\mathbf{x}) > k\\,f\_0(\mathbf{x})\\},
\\]

y supóngase que \\(\mathbb{P}\_{\theta\_0}(f\_1(\mathbf{X}) = k f\_0(\mathbf{X})) = 0\\). Sea \\(\alpha = \mathbb{P}\_{\theta\_0}(\mathbf{X} \in C^\*)\\). Entonces cualquier otra región \\(C\\) con \\(\mathbb{P}\_{\theta\_0}(\mathbf{X} \in C) \le \alpha\\) cumple

\\[
\mathbb{P}\_{\theta\_1}(\mathbf{X} \in C) \le \mathbb{P}\_{\theta\_1}(\mathbf{X} \in C^\*).
\\]

Es decir, \\(C^\*\\) es la región de nivel \\(\alpha\\) más potente.

*Demostración.* Sean \\(\phi^\* = \mathbf{1}\_{C^\*}\\) y \\(\phi = \mathbf{1}\_C\\). Para cada \\(\mathbf{x}\\) se cumple

\\[
\big(\phi^\*(\mathbf{x}) - \phi(\mathbf{x})\big)\big(f\_1(\mathbf{x}) - k f\_0(\mathbf{x})\big) \ge 0 .
\\]

En efecto, si \\(f\_1 > kf\_0\\) entonces \\(\phi^\* = 1 \ge \phi\\); si \\(f\_1 < kf\_0\\) entonces \\(\phi^\* = 0 \le \phi\\); y el conjunto donde \\(f\_1 = kf\_0\\) tiene probabilidad cero bajo \\(\theta\_0\\) y no altera las integrales siguientes (ejercicio 5). Integrando,

\\[
0 \le \int (\phi^\* - \phi)(f\_1 - kf\_0)\\,d\mathbf{x} = \big[\mathbb{P}\_{\theta\_1}(C^\*) - \mathbb{P}\_{\theta\_1}(C)\big] - k\big[\mathbb{P}\_{\theta\_0}(C^\*) - \mathbb{P}\_{\theta\_0}(C)\big].
\\]

El segundo corchete es \\(\alpha - \mathbb{P}\_{\theta\_0}(C) \ge 0\\), y \\(k > 0\\). Por tanto \\(\mathbb{P}\_{\theta\_1}(C^\*) - \mathbb{P}\_{\theta\_1}(C) \ge 0\\). \\(\blacksquare\\)

El cociente \\(f\_1(\mathbf{x})/f\_0(\mathbf{x}) = L(\theta\_1)/L(\theta\_0)\\) es la **razón de verosimilitudes**. El lema dice que la mejor prueba rechaza \\(H\_0\\) cuando los datos son mucho más verosímiles bajo \\(H\_1\\) que bajo \\(H\_0\\). Cada observación se «paga» con su contribución \\(f\_0\\) al error tipo I y se «cobra» con su contribución \\(f\_1\\) a la potencia; la región óptima incluye primero las observaciones con mejor cociente.

En el caso discreto, la condición \\(\mathbb{P}\_{\theta\_0}(f\_1 = kf\_0) = 0\\) suele fallar y no todo nivel \\(\alpha\\) es alcanzable con una región; la teoría general admite entonces pruebas aleatorizadas, que en la práctica se sustituyen por el nivel alcanzable más cercano por debajo de \\(\alpha\\).

**Ejemplo 5.10 (Media normal).** Sea \\(X\_1, \dots, X\_n\\) una muestra de \\(\mathcal{N}(\mu, \sigma^2)\\) con \\(\sigma\\) conocida, y sean \\(H\_0 : \mu = \mu\_0\\) y \\(H\_1 : \mu = \mu\_1\\) con \\(\mu\_1 > \mu\_0\\). Entonces

\\[
\frac{f\_1(\mathbf{x})}{f\_0(\mathbf{x})} = \exp\Big(\frac{1}{2\sigma^2}\sum\_{i=1}^n\big[(x\_i - \mu\_0)^2 - (x\_i - \mu\_1)^2\big]\Big) = \exp\Big(\frac{n(\mu\_1 - \mu\_0)}{\sigma^2}\\,\bar{x} - \frac{n(\mu\_1^2 - \mu\_0^2)}{2\sigma^2}\Big),
\\]

que es creciente en \\(\bar{x}\\) porque \\(\mu\_1 > \mu\_0\\). La región \\(\\{f\_1/f\_0 > k\\}\\) es, por tanto, de la forma \\(\\{\bar{x} > c\\}\\), y para nivel \\(\alpha\\) se toma \\(c = \mu\_0 + z\_\alpha\sigma/\sqrt{n}\\). Es la prueba del ejemplo 5.5.

Lo notable es que la región **no depende de \\(\mu\_1\\)**: es la misma para toda alternativa \\(\mu\_1 > \mu\_0\\). Por tanto la prueba es UMP de nivel \\(\alpha\\) para \\(H\_0 : \mu = \mu\_0\\) contra \\(H\_1 : \mu > \mu\_0\\). Como su potencia es creciente en \\(\mu\\), también tiene nivel \\(\alpha\\) para la nula compuesta \\(H\_0 : \mu \le \mu\_0\\), y es UMP para ese problema.

**Ejemplo 5.11 (Vida media exponencial).** Un fabricante afirma que la tasa de falla de un componente es \\(\lambda\_0\\); se sospecha que es mayor, es decir, que los componentes duran menos. Para \\(H\_0 : \lambda = \lambda\_0\\) contra \\(H\_1 : \lambda = \lambda\_1 > \lambda\_0\\),

\\[
\frac{f\_1}{f\_0} = \Big(\frac{\lambda\_1}{\lambda\_0}\Big)^n \exp\Big(-(\lambda\_1 - \lambda\_0)\sum x\_i\Big),
\\]

decreciente en \\(\sum x\_i\\). La prueba más potente rechaza cuando \\(\sum X\_i\\) es pequeña. Con el pivote \\(2\lambda\_0\sum X\_i \sim \chi^2\_{2n}\\) bajo \\(H\_0\\), la región de nivel \\(\alpha\\) es \\(2\lambda\_0\sum X\_i < \chi^2\_{1-\alpha,\\,2n}\\). De nuevo la región no depende de \\(\lambda\_1\\), y la prueba es UMP para la alternativa \\(\lambda > \lambda\_0\\).

**Familias con razón de verosimilitudes monótona.** Los dos ejemplos comparten una estructura: existe un estadístico \\(T\\) tal que, para \\(\theta\_1 > \theta\_0\\), el cociente \\(L(\theta\_1)/L(\theta\_0)\\) es función monótona de \\(T\\). Toda familia exponencial de un parámetro la tiene. El **teorema de Karlin-Rubin** generaliza los ejemplos: en una familia con razón de verosimilitudes monótona creciente en \\(T\\), la prueba que rechaza cuando \\(T > c\\) es UMP para \\(H\_0 : \theta \le \theta\_0\\) contra \\(H\_1 : \theta > \theta\_0\\) (Casella y Berger, 2002, teorema 8.3.17).

**No hay prueba UMP bilateral.** Para \\(H\_0 : \mu = \mu\_0\\) contra \\(H\_1 : \mu \ne \mu\_0\\) en el modelo normal, la prueba más potente contra \\(\mu\_1 > \mu\_0\\) rechaza con \\(\bar{x}\\) grande, y la más potente contra \\(\mu\_1 < \mu\_0\\) rechaza con \\(\bar{x}\\) pequeño. Ninguna región puede ser óptima contra ambas. La prueba bilateral \\(|Z| > z\_{\alpha/2}\\) es un compromiso razonable, y es óptima dentro de una clase restringida (la de pruebas insesgadas), cuyo estudio queda fuera de este curso.

---

## 5.2.2 Pruebas de razón de verosimilitudes

Para hipótesis compuestas generales se sustituye cada verosimilitud por su máximo.

**Definición 5.12.** El **estadístico de razón de verosimilitudes** para \\(H\_0 : \theta \in \Theta\_0\\) contra \\(H\_1 : \theta \in \Theta\_0^c\\) es

\\[
\Lambda(\mathbf{x}) = \frac{\sup\_{\theta \in \Theta\_0} L(\theta; \mathbf{x})}{\sup\_{\theta \in \Theta} L(\theta; \mathbf{x})} = \frac{L(\hat{\theta}\_0)}{L(\hat{\theta})},
\\]

donde \\(\hat{\theta}\\) es el EMV sin restricciones y \\(\hat{\theta}\_0\\) el EMV restringido a \\(\Theta\_0\\). Una **prueba de razón de verosimilitudes (PRV)** rechaza \\(H\_0\\) cuando \\(\Lambda(\mathbf{x}) \le k\\), con \\(k\\) elegido para el nivel deseado.

Siempre \\(0 \le \Lambda \le 1\\). Un valor cercano a 1 indica que restringir el parámetro a \\(\Theta\_0\\) casi no reduce la verosimilitud: los datos son compatibles con \\(H\_0\\). Cuando ambas hipótesis son simples, la PRV es la prueba de Neyman-Pearson.

**Ejemplo 5.13 (La prueba \\(t\\) como PRV).** Sea \\(X\_1, \dots, X\_n\\) una muestra de \\(\mathcal{N}(\mu, \sigma^2)\\) con ambos parámetros desconocidos, y \\(H\_0 : \mu = \mu\_0\\) contra \\(H\_1 : \mu \ne \mu\_0\\). Por el ejemplo 3.12, sin restricciones \\(\hat{\mu} = \bar{x}\\) y \\(\hat{\sigma}^2 = \frac{1}{n}\sum(x\_i - \bar{x})^2\\). Bajo \\(H\_0\\), el mismo cálculo con \\(\mu = \mu\_0\\) fijo da \\(\hat{\sigma}\_0^2 = \frac{1}{n}\sum (x\_i - \mu\_0)^2\\). En el máximo, la verosimilitud normal vale \\((2\pi\hat{\sigma}^2)^{-n/2}e^{-n/2}\\), de modo que

\\[
\Lambda = \Big(\frac{\hat{\sigma}^2}{\hat{\sigma}\_0^2}\Big)^{n/2}.
\\]

Por la identidad \\(\sum (x\_i - \mu\_0)^2 = \sum (x\_i - \bar{x})^2 + n(\bar{x} - \mu\_0)^2\\),

\\[
\frac{\hat{\sigma}\_0^2}{\hat{\sigma}^2} = 1 + \frac{n(\bar{x} - \mu\_0)^2}{\sum (x\_i - \bar{x})^2} = 1 + \frac{t^2}{n-1}, \qquad t = \frac{\bar{x} - \mu\_0}{s/\sqrt{n}} .
\\]

Así \\(\Lambda = (1 + t^2/(n-1))^{-n/2}\\) es decreciente en \\(|t|\\), y la PRV rechaza cuando \\(|t|\\) es grande. Por el corolario 2.16, la prueba de nivel \\(\alpha\\) rechaza cuando \\(|t| > t\_{\alpha/2,\\,n-1}\\): es la **prueba \\(t\\) de Student**.

En este ejemplo la distribución de \\(\Lambda\\) bajo \\(H\_0\\) se obtuvo exactamente. Cuando no es posible, se recurre a su distribución asintótica.

**Teorema 5.14 (Wilks).** Bajo condiciones de regularidad análogas a las de la sección 3.3, si \\(\Theta \subseteq \mathbb{R}^k\\) es abierto, \\(\Theta\_0\\) es un subconjunto de dimensión \\(k - r\\) definido por \\(r\\) restricciones, y el verdadero \\(\theta\\) está en el interior de \\(\Theta\_0\\), entonces bajo \\(H\_0\\)

\\[
-2\ln\Lambda\_n \xrightarrow{d} \chi^2\_r .
\\]

La prueba asintótica de nivel \\(\alpha\\) rechaza \\(H\_0\\) cuando \\(-2\ln\Lambda > \chi^2\_{\alpha, r}\\).

*Idea de la demostración para \\(k = r = 1\\) y \\(\Theta\_0 = \\{\theta\_0\\}\\).* Un desarrollo de Taylor de \\(\ell\\) alrededor del EMV, donde \\(\ell'(\hat{\theta}) = 0\\), da

\\[
\ell(\theta\_0) \approx \ell(\hat{\theta}) + \frac{1}{2}\ell''(\hat{\theta})(\theta\_0 - \hat{\theta})^2,
\\]

de modo que \\(-2\ln\Lambda = 2[\ell(\hat{\theta}) - \ell(\theta\_0)] \approx -\ell''(\hat{\theta})\\,(\hat{\theta} - \theta\_0)^2\\). Por la ley de los grandes números, \\(-\ell''(\hat{\theta})/n \to I(\theta\_0)\\), y por la normalidad asintótica del EMV, \\(\sqrt{nI(\theta\_0)}(\hat{\theta} - \theta\_0) \xrightarrow{d} \mathcal{N}(0,1)\\). El producto converge al cuadrado de una normal estándar, que es \\(\chi^2\_1\\). La demostración rigurosa controla el residuo del desarrollo; puede verse en Casella y Berger (2002, teorema 10.3.1). \\(\square\\)

El número de grados de libertad es el número de parámetros que \\(H\_0\\) fija. El teorema de Wilks es la base de las pruebas ji cuadrada de la Unidad 6 y de muchas pruebas en modelos lineales generalizados.

**Ejemplo 5.15 (Poisson).** Para \\(H\_0 : \lambda = \lambda\_0\\) con una muestra de \\(\mathrm{Poisson}(\lambda)\\), \\(\hat{\lambda} = \bar{x}\\) y

\\[
-2\ln\Lambda = 2n\Big[\bar{x}\ln\frac{\bar{x}}{\lambda\_0} - (\bar{x} - \lambda\_0)\Big].
\\]

Con \\(n = 30\\) días, \\(\bar{x} = 4.6\\) accidentes por día y \\(\lambda\_0 = 4\\), se obtiene \\(-2\ln\Lambda = 2.574\\), menor que \\(\chi^2\_{0.05,1} = 3.841\\): no se rechaza \\(H\_0\\) al 5 %. El valor p asintótico es \\(\mathbb{P}(\chi^2\_1 > 2.574) \approx 0.109\\).
