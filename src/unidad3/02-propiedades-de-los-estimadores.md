# 3.2 Propiedades de los estimadores

Un mismo parámetro admite muchos estimadores: para \\(\theta\\) en \\(\mathrm{Unif}(0,\theta)\\) se tienen ya \\(2\overline{X}\\) y \\(X\_{(n)}\\). Para elegir entre ellos hay que juzgar su comportamiento **antes** de observar los datos, es decir, a través de su distribución muestral. Ningún criterio evalúa una estimación aislada; lo que se evalúa es el procedimiento.

---

## 3.2.1 Sesgo, varianza y error cuadrático medio

**Definición 3.16.** Sea \\(\hat{\theta}\\) un estimador de \\(\theta \in \mathbb{R}\\) con segundo momento finito.

1. El **sesgo** de \\(\hat{\theta}\\) es \\(\mathrm{sesgo}\_\theta(\hat{\theta}) = \mathbb{E}\_\theta[\hat{\theta}] - \theta\\). El estimador es **insesgado** si su sesgo es cero para todo \\(\theta \in \Theta\\).
2. El **error cuadrático medio** de \\(\hat{\theta}\\) es \\(\mathrm{ECM}\_\theta(\hat{\theta}) = \mathbb{E}\_\theta\big[(\hat{\theta} - \theta)^2\big]\\).

El subíndice \\(\theta\\) recuerda que las esperanzas se calculan con la distribución \\(f(x; \theta)\\): el sesgo y el ECM son funciones del parámetro.

**Proposición 3.17 (Descomposición del ECM).** \\(\mathrm{ECM}\_\theta(\hat{\theta}) = \mathrm{Var}\_\theta(\hat{\theta}) + \mathrm{sesgo}\_\theta(\hat{\theta})^2\\).

*Demostración.* Sea \\(m = \mathbb{E}\_\theta[\hat{\theta}]\\). Entonces

\\[
\mathbb{E}\big[(\hat{\theta} - \theta)^2\big] = \mathbb{E}\big[(\hat{\theta} - m)^2\big] + 2(m - \theta)\\,\mathbb{E}[\hat{\theta} - m] + (m - \theta)^2,
\\]

y el término central es cero. \\(\blacksquare\\)

El ECM mide simultáneamente la exactitud (sesgo) y la precisión (varianza). Para estimadores insesgados coincide con la varianza.

**Ejemplo 3.18 (Varianza normal).** Sea \\(X\_1, \dots, X\_n\\) una muestra de \\(\mathcal{N}(\mu, \sigma^2)\\) y considérense los estimadores \\(c\sum\_{i=1}^n (X\_i - \overline{X})^2\\) con \\(c > 0\\). Por el teorema 2.14, \\(W = \sum (X\_i - \overline{X})^2/\sigma^2 \sim \chi^2\_{n-1}\\), con media \\(n-1\\) y varianza \\(2(n-1)\\). Entonces

\\[
\mathrm{ECM}(c\\,\sigma^2 W) = \sigma^4\Big[c^2\cdot 2(n-1) + \big(c(n-1) - 1\big)^2\Big] = \sigma^4\Big[c^2(n^2 - 1) - 2c(n-1) + 1\Big].
\\]

Esta parábola en \\(c\\) alcanza su mínimo en \\(c = 1/(n+1)\\). Comparando tres valores:

| Estimador | \\(c\\) | Sesgo | ECM\\(/\sigma^4\\) |
|---|---|---|---|
| \\(S^2\\) (insesgado) | \\(1/(n-1)\\) | \\(0\\) | \\(2/(n-1)\\) |
| \\(\hat{\sigma}^2\\) (EMV) | \\(1/n\\) | \\(-\sigma^2/n\\) | \\((2n-1)/n^2\\) |
| Mínimo ECM | \\(1/(n+1)\\) | \\(-2\sigma^2/(n+1)\\) | \\(2/(n+1)\\) |

Para todo \\(n \ge 2\\) se cumple \\(2/(n+1) < (2n-1)/n^2 < 2/(n-1)\\). El estimador insesgado es el de **mayor** error cuadrático medio de los tres. Ser insesgado es una propiedad deseable, pero no garantiza estar más cerca del parámetro.

**Ejemplo 3.19 (Uniforme).** Para \\(\mathrm{Unif}(0,\theta)\\), el corolario 2.23 aplicado a \\(X\_{(n)}/\theta\\) da \\(\mathbb{E}[X\_{(n)}] = \frac{n}{n+1}\theta\\) y \\(\mathrm{Var}(X\_{(n)}) = \frac{n\theta^2}{(n+1)^2(n+2)}\\). Para los tres estimadores naturales:

| Estimador | Sesgo | ECM |
|---|---|---|
| \\(2\overline{X}\\) (momentos) | \\(0\\) | \\(\dfrac{\theta^2}{3n}\\) |
| \\(X\_{(n)}\\) (EMV) | \\(-\dfrac{\theta}{n+1}\\) | \\(\dfrac{2\theta^2}{(n+1)(n+2)}\\) |
| \\(\frac{n+1}{n}X\_{(n)}\\) | \\(0\\) | \\(\dfrac{\theta^2}{n(n+2)}\\) |

El ECM de \\(2\overline{X}\\) decrece como \\(1/n\\); el de los estimadores basados en el máximo, como \\(1/n^2\\). Para \\(n = 10\\), el ECM de \\(\frac{11}{10}X\_{(10)}\\) es casi tres veces menor que el de \\(2\overline{X}\\), y la ventaja crece con \\(n\\).

**Comparación de estimadores.** Se dice que \\(\hat{\theta}\_1\\) es **mejor** que \\(\hat{\theta}\_2\\) (en ECM) si \\(\mathrm{ECM}\_\theta(\hat{\theta}\_1) \le \mathrm{ECM}\_\theta(\hat{\theta}\_2)\\) para todo \\(\theta\\), con desigualdad estricta para algún \\(\theta\\). Este orden es parcial: con frecuencia ninguno de dos estimadores domina al otro. El caso extremo es el estimador constante \\(\hat{\theta} \equiv \theta\_0\\), que ignora los datos y, sin embargo, tiene ECM cero cuando \\(\theta = \theta\_0\\); ningún estimador razonable lo supera en ese punto. Por eso no existe, en general, un estimador de ECM mínimo uniforme. Una salida clásica es restringir la comparación a los estimadores insesgados, que excluye a los constantes; esa es la ruta de la sección 3.3.

---

## 3.2.2 Consistencia

Las propiedades anteriores se refieren a un \\(n\\) fijo. La consistencia exige que el estimador se acerque al parámetro cuando la muestra crece.

**Definición 3.20.** Una sucesión de estimadores \\(\hat{\theta}\_n = \hat{\theta}(X\_1, \dots, X\_n)\\) es **consistente** para \\(\theta\\) si \\(\hat{\theta}\_n \xrightarrow{P} \theta\\) para todo \\(\theta \in \Theta\\), es decir, si para todo \\(\varepsilon > 0\\),

\\[
\lim\_{n \to \infty} \mathbb{P}\_\theta\big(|\hat{\theta}\_n - \theta| > \varepsilon\big) = 0 .
\\]

La consistencia es una exigencia mínima: un estimador que no la cumple no se acerca al parámetro ni siquiera con información ilimitada. El criterio práctico más útil es el siguiente.

**Teorema 3.21.** Si \\(\mathrm{ECM}\_\theta(\hat{\theta}\_n) \to 0\\) para todo \\(\theta\\), entonces \\(\hat{\theta}\_n\\) es consistente. En particular, basta que \\(\mathrm{sesgo}\_\theta(\hat{\theta}\_n) \to 0\\) y \\(\mathrm{Var}\_\theta(\hat{\theta}\_n) \to 0\\).

*Demostración.* Por la desigualdad de Markov aplicada a \\((\hat{\theta}\_n - \theta)^2\\),

\\[
\mathbb{P}\_\theta\big(|\hat{\theta}\_n - \theta| > \varepsilon\big) \le \frac{\mathbb{E}\_\theta[(\hat{\theta}\_n - \theta)^2]}{\varepsilon^2} = \frac{\mathrm{ECM}\_\theta(\hat{\theta}\_n)}{\varepsilon^2} \to 0 .
\\]

La segunda afirmación se sigue de la proposición 3.17. \\(\blacksquare\\)

El recíproco es falso: un estimador puede ser consistente sin que su ECM tienda a cero, e incluso sin tener ECM finito (ejercicio 12).

**Ejemplo 3.22.** Todos los estimadores de las tablas de los ejemplos 3.18 y 3.19 tienen ECM que tiende a cero, de modo que todos son consistentes. \\(S^2\\) y \\(\hat{\sigma}^2\\) son consistentes para cualquier población con varianza finita, por el teorema 2.26, aunque no sea normal.

**Proposición 3.23 (Consistencia del método de momentos).** Si \\(\mathbb{E}\_\theta|X|^k < \infty\\) y \\(\theta = h(\mu\_1, \dots, \mu\_k)\\) con \\(h\\) continua, el estimador por momentos \\(\tilde{\theta}\_n = h(\hat{\mu}\_1, \dots, \hat{\mu}\_k)\\) es consistente.

*Demostración.* Por la ley de los grandes números, cada \\(\hat{\mu}\_r \xrightarrow{P} \mu\_r\\); la convergencia en probabilidad de cada componente implica la del vector, y se aplica el teorema de mapeo continuo. \\(\blacksquare\\)

**Consistencia del EMV.** Bajo condiciones de regularidad (el soporte de \\(f(x;\theta)\\) no depende de \\(\theta\\), el parámetro es identificable, \\(\Theta\\) es abierto y \\(f\\) es suficientemente suave en \\(\theta\\)), el EMV es consistente. Además es **asintóticamente normal**:

\\[
\sqrt{n}\\,(\hat{\theta}\_n - \theta) \xrightarrow{d} \mathcal{N}\Big(0, \frac{1}{I(\theta)}\Big),
\\]

donde \\(I(\theta)\\) es la información de Fisher que se define en la sección 3.3. La demostración, que combina la ley de los grandes números, el teorema central del límite y un desarrollo de Taylor de \\(\ell'\\), puede consultarse en Casella y Berger (2002, sección 10.1) o en Hogg, McKean y Craig (2019, sección 6.2). En este libro el resultado se usa para construir intervalos de confianza aproximados (sección 4.4) y se verifica por simulación en el laboratorio. El ejemplo 2.28, en el que \\(\sqrt{n}(1/\overline{X} - \lambda) \xrightarrow{d} \mathcal{N}(0, \lambda^2)\\), es un caso particular.
