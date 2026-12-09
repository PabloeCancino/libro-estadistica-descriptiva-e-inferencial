# 2.1 Muestra aleatoria y estadísticos

La Unidad 1 terminó con un modelo: los datos son valores observados de variables aleatorias independientes con la distribución de la población. Esta unidad lo toma como punto de partida y estudia cómo se distribuyen las cantidades que se calculan con los datos.

**Definición 2.1 (Muestra aleatoria).** Las variables aleatorias \\(X\_1, \dots, X\_n\\) forman una **muestra aleatoria de tamaño \\(n\\)** de la distribución \\(F\\) si son independientes y cada una tiene función de distribución \\(F\\). Se escribe \\(X\_1, \dots, X\_n \overset{\text{iid}}{\sim} F\\). Si \\(F\\) tiene densidad o masa \\(f\\), la densidad (o masa) conjunta de la muestra es

\\[
f(x\_1, \dots, x\_n) = \prod\_{i=1}^n f(x\_i).
\\]

**Definición 2.2 (Estadístico y distribución muestral).** Un **estadístico** es una variable aleatoria de la forma \\(T = t(X\_1, \dots, X\_n)\\), donde \\(t\\) es una función que no depende de parámetros desconocidos. La distribución de probabilidad de \\(T\\) se llama **distribución muestral** de \\(T\\).

Son estadísticos la media muestral \\(\overline{X}\\), la varianza muestral \\(S^2\\), el máximo \\(X\_{(n)}\\) y la proporción muestral \\(\hat{p}\\). En cambio, \\((\overline{X} - \mu)/\sigma\\) no es un estadístico si \\(\mu\\) o \\(\sigma\\) son desconocidos. La distinción importa: un estadístico puede calcularse con los datos, y su distribución muestral describe cómo variaría su valor si se repitiera el muestreo. Las mayúsculas (\\(\overline{X}\\), \\(S^2\\)) denotan las variables aleatorias; las minúsculas (\\(\bar{x}\\), \\(s^2\\)), sus valores observados.

---

## 2.1.1 Repaso operativo de variables aleatorias, esperanza y funciones generadoras

Se reúnen aquí, sin demostración, los resultados del libro de *Probabilidad* que se usan en todo este libro. Las referencias entre paréntesis indican dónde se demuestran allí.

**Esperanza y varianza de combinaciones lineales.** Si \\(X\_1, \dots, X\_n\\) tienen media y varianza finitas y \\(a\_1, \dots, a\_n\\) son constantes,

\\[
\mathbb{E}\Big[\sum\_{i=1}^n a\_i X\_i\Big] = \sum\_{i=1}^n a\_i\\, \mathbb{E}[X\_i], \qquad \mathrm{Var}\Big(\sum\_{i=1}^n a\_i X\_i\Big) = \sum\_{i=1}^n a\_i^2\\, \mathrm{Var}(X\_i) + 2\sum\_{i<j} a\_i a\_j\\, \mathrm{Cov}(X\_i, X\_j).
\\]

Si las variables son independientes, las covarianzas se anulan.

**Función generadora de momentos.** \\(M\_X(t) = \mathbb{E}[e^{tX}]\\), cuando es finita en un intervalo \\((-h, h)\\). Sus propiedades esenciales son:

1. \\(M\_X^{(k)}(0) = \mathbb{E}[X^k]\\);
2. \\(M\_{a + bX}(t) = e^{at} M\_X(bt)\\);
3. si \\(X\\) y \\(Y\\) son independientes, \\(M\_{X+Y}(t) = M\_X(t)\\, M\_Y(t)\\);
4. **unicidad**: si \\(M\_X = M\_Y\\) en un intervalo abierto que contiene al cero, \\(X\\) y \\(Y\\) tienen la misma distribución (Teorema 4.26 de *Probabilidad*).

| Distribución | Densidad o masa | \\(M\_X(t)\\) | Media | Varianza |
|---|---|---|---|---|
| \\(\mathrm{Bernoulli}(p)\\) | \\(p^x(1-p)^{1-x}\\), \\(x \in \\{0,1\\}\\) | \\(1 - p + pe^t\\) | \\(p\\) | \\(p(1-p)\\) |
| \\(\mathrm{Bin}(n, p)\\) | \\(\binom{n}{x}p^x(1-p)^{n-x}\\) | \\((1 - p + pe^t)^n\\) | \\(np\\) | \\(np(1-p)\\) |
| \\(\mathrm{Poisson}(\lambda)\\) | \\(e^{-\lambda}\lambda^x/x!\\) | \\(\exp(\lambda(e^t - 1))\\) | \\(\lambda\\) | \\(\lambda\\) |
| \\(\mathcal{N}(\mu, \sigma^2)\\) | \\(\frac{1}{\sigma\sqrt{2\pi}}e^{-(x-\mu)^2/(2\sigma^2)}\\) | \\(\exp(\mu t + \sigma^2 t^2/2)\\) | \\(\mu\\) | \\(\sigma^2\\) |
| \\(\mathrm{Gamma}(\alpha, \beta)\\) | \\(\frac{\beta^\alpha}{\Gamma(\alpha)}x^{\alpha-1}e^{-\beta x}\\), \\(x > 0\\) | \\((1 - t/\beta)^{-\alpha}\\), \\(t < \beta\\) | \\(\alpha/\beta\\) | \\(\alpha/\beta^2\\) |
| \\(\mathrm{Exp}(\lambda)\\) | \\(\lambda e^{-\lambda x}\\), \\(x > 0\\) | \\(\lambda/(\lambda - t)\\), \\(t < \lambda\\) | \\(1/\lambda\\) | \\(1/\lambda^2\\) |

La exponencial es el caso \\(\mathrm{Gamma}(1, \lambda)\\). Como en *Probabilidad*, el segundo parámetro de la gamma es una **tasa**.

**Vectores aleatorios.** Para un vector \\(\mathbf{X} = (X\_1, \dots, X\_n)\\), la función generadora de momentos conjunta es \\(M\_{\mathbf{X}}(\mathbf{t}) = \mathbb{E}[\exp(\mathbf{t}^\top \mathbf{X})]\\), \\(\mathbf{t} \in \mathbb{R}^n\\). Se usará el siguiente resultado, cuya demostración requiere la teoría de la transformada de Laplace y puede consultarse en Casella y Berger (2002, sección 4.6).

**Teorema 2.3 (Unicidad multivariada).** Si \\(M\_{\mathbf{X}}\\) y \\(M\_{\mathbf{Y}}\\) son finitas y coinciden en un entorno del origen de \\(\mathbb{R}^n\\), entonces \\(\mathbf{X}\\) y \\(\mathbf{Y}\\) tienen la misma distribución conjunta. En particular, si \\(M\_{\mathbf{X}}(\mathbf{t}) = \prod\_{i=1}^n M\_{X\_i}(t\_i)\\) en un entorno del origen, las variables \\(X\_1, \dots, X\_n\\) son independientes.

La segunda afirmación se sigue de la primera: el producto \\(\prod\_i M\_{X\_i}(t\_i)\\) es la generadora conjunta de un vector con las mismas marginales y componentes independientes. El apéndice F explica el origen de este teorema y ofrece demostraciones del resultado principal de la sección 2.2 que prescinden de él.

**Teoremas límite.** Si \\(X\_1, X\_2, \dots\\) son iid con media \\(\mu\\) y varianza \\(\sigma^2 < \infty\\):

- **Ley de los grandes números:** \\(\overline{X}\_n \xrightarrow{P} \mu\\) (y casi seguramente).
- **Teorema central del límite:** \\(\sqrt{n}\\,(\overline{X}\_n - \mu)/\sigma \xrightarrow{d} \mathcal{N}(0, 1)\\).
- **Teorema de Slutsky:** si \\(Y\_n \xrightarrow{d} Y\\) y \\(W\_n \xrightarrow{P} c\\) (constante), entonces \\(Y\_n + W\_n \xrightarrow{d} Y + c\\) y \\(W\_n Y\_n \xrightarrow{d} cY\\).
- **Mapeo continuo:** si \\(W\_n \xrightarrow{P} c\\) y \\(g\\) es continua en \\(c\\), entonces \\(g(W\_n) \xrightarrow{P} g(c)\\).

---

## 2.1.2 Distribución de la media muestral y de la proporción muestral

**Teorema 2.4 (Momentos de la media y la varianza muestrales).** Sea \\(X\_1, \dots, X\_n\\) una muestra aleatoria de una distribución con media \\(\mu\\) y varianza \\(\sigma^2 < \infty\\). Entonces

\\[
\mathbb{E}[\overline{X}] = \mu, \qquad \mathrm{Var}(\overline{X}) = \frac{\sigma^2}{n}, \qquad \mathbb{E}[S^2] = \sigma^2 .
\\]

*Demostración.* Las dos primeras igualdades son el repaso anterior con \\(a\_i = 1/n\\): \\(\mathrm{Var}(\overline{X}) = n \cdot \sigma^2/n^2\\). Para la tercera, por la proposición 1.16 aplicada a las variables aleatorias,

\\[
(n-1)S^2 = \sum\_{i=1}^n X\_i^2 - n\overline{X}^2 .
\\]

Como \\(\mathbb{E}[X\_i^2] = \sigma^2 + \mu^2\\) y \\(\mathbb{E}[\overline{X}^2] = \mathrm{Var}(\overline{X}) + \mu^2 = \sigma^2/n + \mu^2\\), se obtiene \\(\mathbb{E}[(n-1)S^2] = n(\sigma^2 + \mu^2) - (\sigma^2 + n\mu^2) = (n-1)\sigma^2\\). \\(\blacksquare\\)

La media muestral está centrada en \\(\mu\\), y su dispersión disminuye como \\(\sigma/\sqrt{n}\\). A esta desviación estándar se le llama **error estándar** de la media. Para reducir el error estándar a la mitad hay que cuadruplicar el tamaño de muestra. La tercera igualdad justifica el divisor \\(n - 1\\) de la definición 1.15.

El teorema 2.4 da los dos primeros momentos de \\(\overline{X}\\) para cualquier población. La distribución completa depende de \\(F\\), y en algunos casos se obtiene de manera exacta con la función generadora.

**Proposición 2.5.** Sea \\(X\_1, \dots, X\_n\\) una muestra aleatoria.

1. Si \\(X\_i \sim \mathcal{N}(\mu, \sigma^2)\\), entonces \\(\overline{X} \sim \mathcal{N}(\mu, \sigma^2/n)\\).
2. Si \\(X\_i \sim \mathrm{Poisson}(\lambda)\\), entonces \\(n\overline{X} = \sum X\_i \sim \mathrm{Poisson}(n\lambda)\\).
3. Si \\(X\_i \sim \mathrm{Gamma}(\alpha, \beta)\\), entonces \\(\sum X\_i \sim \mathrm{Gamma}(n\alpha, \beta)\\) y \\(\overline{X} \sim \mathrm{Gamma}(n\alpha, n\beta)\\). En particular, si \\(X\_i \sim \mathrm{Exp}(\lambda)\\), \\(\overline{X} \sim \mathrm{Gamma}(n, n\lambda)\\).

*Demostración.* (1) Por las propiedades 2 y 3,

\\[
M\_{\overline{X}}(t) = \prod\_{i=1}^n M\_{X\_i}(t/n) = \exp\Big(\mu \frac{t}{n} + \frac{\sigma^2 t^2}{2n^2}\Big)^n = \exp\Big(\mu t + \frac{(\sigma^2/n)\\, t^2}{2}\Big),
\\]

que es la generadora de \\(\mathcal{N}(\mu, \sigma^2/n)\\); se concluye por unicidad. (2) \\(M\_{\sum X\_i}(t) = \exp(\lambda(e^t - 1))^n = \exp(n\lambda(e^t - 1))\\). (3) \\(M\_{\sum X\_i}(t) = (1 - t/\beta)^{-n\alpha}\\), y \\(M\_{\overline{X}}(t) = (1 - t/(n\beta))^{-n\alpha}\\). \\(\blacksquare\\)

**La proporción muestral.** Si la variable de interés es dicotómica (éxito o fracaso), se modela con \\(X\_i \sim \mathrm{Bernoulli}(p)\\) y la **proporción muestral** es \\(\hat{p} = \overline{X}\\). Entonces \\(n\hat{p} \sim \mathrm{Bin}(n, p)\\), y por el teorema 2.4,

\\[
\mathbb{E}[\hat{p}] = p, \qquad \mathrm{Var}(\hat{p}) = \frac{p(1-p)}{n} .
\\]

El error estándar \\(\sqrt{p(1-p)/n}\\) es máximo cuando \\(p = 1/2\\), y nunca excede \\(1/(2\sqrt{n})\\). Esta cota es la base del cálculo conservador del tamaño de muestra en las encuestas (sección 4.4).

> **Muestreo sin reemplazo.** Si se extrae una m.a.s. sin reemplazo de una población finita de \\(N\\) unidades, las \\(X\_i\\) ya no son independientes y la varianza de la media es \\(\dfrac{\sigma^2}{n}\cdot\dfrac{N-n}{N-1}\\). El factor \\((N-n)/(N-1)\\) se llama **corrección por población finita**; se deduce con las probabilidades de inclusión de la proposición 1.33 y se estudia en *Teoría del Muestreo*. Cuando \\(n/N\\) es pequeño, el factor es cercano a 1 y el modelo de muestra aleatoria es una buena aproximación.

**Ejemplo 2.6.** El tiempo de atención en una ventanilla sigue una distribución exponencial con media de 4 minutos, es decir, \\(\lambda = 1/4\\). Para una muestra de \\(n = 10\\) clientes, \\(\overline{X} \sim \mathrm{Gamma}(10, 2.5)\\), con media 4 y desviación estándar \\(4/\sqrt{10} \approx 1.26\\). La probabilidad de que el tiempo promedio exceda 6 minutos es

\\[
\mathbb{P}(\overline{X} > 6) = \mathbb{P}(\mathrm{Gamma}(10, 2.5) > 6) \approx 0.0699,
\\]

calculada con `stats.gamma(a=10, scale=1/2.5).sf(6)`. La aproximación normal del teorema central del límite daría \\(1 - \Phi((6-4)/1.265) \approx 0.0569\\). Con \\(n = 10\\) y una población tan asimétrica, la aproximación subestima la cola derecha en una quinta parte; la sección 2.4 vuelve sobre este punto.
