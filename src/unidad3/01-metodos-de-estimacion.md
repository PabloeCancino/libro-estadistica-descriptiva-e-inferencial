# 3.1 Métodos de estimación

En esta unidad la población se describe con una **familia paramétrica** de distribuciones \\(\\{f(x; \theta) : \theta \in \Theta\\}\\), donde \\(f\\) es una densidad o una función de masa y \\(\Theta \subseteq \mathbb{R}^k\\) es el **espacio paramétrico**. Se observa una muestra aleatoria \\(X\_1, \dots, X\_n\\) de \\(f(x; \theta)\\) con \\(\theta\\) desconocido, y se quiere aproximar \\(\theta\\) con los datos.

**Definición 3.1 (Estimador).** Un **estimador** de \\(\theta\\) es un estadístico \\(\hat{\theta} = \hat{\theta}(X\_1, \dots, X\_n)\\) que toma valores en \\(\Theta\\) (o en un conjunto que lo contiene). Su valor observado \\(\hat{\theta}(x\_1, \dots, x\_n)\\) es una **estimación**.

La definición no exige nada a \\(\hat{\theta}\\) más allá de ser una función de los datos. Esta sección presenta dos métodos generales para construir estimadores; la sección 3.2 establece criterios para compararlos.

---

## 3.1.1 Método de momentos

El método más antiguo, propuesto por Karl Pearson en 1894, iguala momentos de la población con momentos de la muestra.

**Definición 3.2.** Sean \\(\mu\_r(\theta) = \mathbb{E}\_\theta[X^r]\\) los momentos poblacionales y \\(\hat{\mu}\_r = \frac{1}{n}\sum\_{i=1}^n X\_i^r\\) los momentos muestrales. Si \\(\theta = (\theta\_1, \dots, \theta\_k)\\), el **estimador por el método de momentos** \\(\tilde{\theta}\\) es la solución del sistema

\\[
\mu\_r(\theta) = \hat{\mu}\_r, \qquad r = 1, \dots, k .
\\]

La justificación es la ley de los grandes números: \\(\hat{\mu}\_r \xrightarrow{P} \mu\_r(\theta)\\). Si el sistema define \\(\theta = h(\mu\_1, \dots, \mu\_k)\\) con \\(h\\) continua, entonces \\(\tilde{\theta} = h(\hat{\mu}\_1, \dots, \hat{\mu}\_k) \xrightarrow{P} \theta\\) por mapeo continuo. En lugar de los momentos ordinarios pueden usarse los centrados, lo que suele simplificar el álgebra.

**Ejemplo 3.3 (Exponencial).** Si \\(X\_i \sim \mathrm{Exp}(\lambda)\\), \\(\mu\_1 = 1/\lambda\\). La ecuación \\(1/\lambda = \overline{X}\\) da \\(\tilde{\lambda} = 1/\overline{X}\\).

**Ejemplo 3.4 (Normal).** Si \\(X\_i \sim \mathcal{N}(\mu, \sigma^2)\\), las ecuaciones \\(\mu = \overline{X}\\) y \\(\sigma^2 + \mu^2 = \frac{1}{n}\sum X\_i^2\\) dan

\\[
\tilde{\mu} = \overline{X}, \qquad \tilde{\sigma}^2 = \frac{1}{n}\sum\_{i=1}^n X\_i^2 - \overline{X}^2 = \frac{1}{n}\sum\_{i=1}^n (X\_i - \overline{X})^2 = \frac{n-1}{n}S^2 .
\\]

**Ejemplo 3.5 (Gamma).** Si \\(X\_i \sim \mathrm{Gamma}(\alpha, \beta)\\), se tiene media \\(\alpha/\beta\\) y varianza \\(\alpha/\beta^2\\). Igualando con \\(\overline{X}\\) y \\(\hat{\sigma}^2 = \frac{1}{n}\sum (X\_i - \overline{X})^2\\),

\\[
\tilde{\beta} = \frac{\overline{X}}{\hat{\sigma}^2}, \qquad \tilde{\alpha} = \frac{\overline{X}^2}{\hat{\sigma}^2} .
\\]

**Ejemplo 3.6 (Uniforme).** Si \\(X\_i \sim \mathrm{Unif}(0, \theta)\\), \\(\mu\_1 = \theta/2\\) y \\(\tilde{\theta} = 2\overline{X}\\). Este estimador puede ser absurdo: con los datos \\(1, 2, 9\\) se obtiene \\(\tilde{\theta} = 8\\), aunque una observación vale 9 y, por tanto, \\(\theta \ge 9\\) con certeza. El método de momentos no usa toda la información de la muestra; la máxima verosimilitud corrige este defecto.

---

## 3.1.2 Máxima verosimilitud con un parámetro

El método de máxima verosimilitud, sistematizado por R. A. Fisher entre 1912 y 1922, elige el valor del parámetro que hace más probable la muestra observada.

**Definición 3.7 (Verosimilitud).** Dados los datos \\(\mathbf{x} = (x\_1, \dots, x\_n)\\), la **función de verosimilitud** es

\\[
L(\theta) = L(\theta; \mathbf{x}) = \prod\_{i=1}^n f(x\_i; \theta), \qquad \theta \in \Theta,
\\]

y la **log-verosimilitud** es \\(\ell(\theta) = \ln L(\theta) = \sum\_{i=1}^n \ln f(x\_i; \theta)\\).

La verosimilitud es la densidad conjunta de la muestra, pero leída al revés: los datos están fijos y la variable es \\(\theta\\). No es una densidad en \\(\theta\\) y no tiene por qué integrar 1. En el caso discreto, \\(L(\theta)\\) es literalmente la probabilidad de haber observado \\(\mathbf{x}\\) si el parámetro fuera \\(\theta\\).

**Definición 3.8 (Estimador de máxima verosimilitud).** Un **estimador de máxima verosimilitud (EMV)** es un estadístico \\(\hat{\theta}\\) tal que, para cada \\(\mathbf{x}\\),

\\[
L(\hat{\theta}(\mathbf{x}); \mathbf{x}) = \max\_{\theta \in \Theta} L(\theta; \mathbf{x}) .
\\]

Como el logaritmo es creciente, maximizar \\(L\\) equivale a maximizar \\(\ell\\), que es una suma y se deriva con más facilidad. Si \\(\Theta\\) es un intervalo abierto y \\(\ell\\) es derivable, el EMV satisface la **ecuación de verosimilitud**

\\[
\ell'(\theta) = \sum\_{i=1}^n \frac{\partial}{\partial\theta}\ln f(x\_i; \theta) = 0 .
\\]

Una solución de esta ecuación es un punto crítico; hay que verificar que es un máximo global, por ejemplo con \\(\ell'' < 0\\) en todo \\(\Theta\\) (concavidad), o comparando con los valores en la frontera.

**Ejemplo 3.9 (Bernoulli).** Si \\(X\_i \sim \mathrm{Bernoulli}(p)\\) y \\(y = \sum x\_i\\),

\\[
\ell(p) = y \ln p + (n - y)\ln(1-p), \qquad \ell'(p) = \frac{y}{p} - \frac{n-y}{1-p} .
\\]

Si \\(0 < y < n\\), la ecuación \\(\ell'(p) = 0\\) da \\(\hat{p} = y/n = \bar{x}\\), y \\(\ell''(p) = -y/p^2 - (n-y)/(1-p)^2 < 0\\) confirma el máximo. Si \\(y = 0\\), \\(\ell(p) = n\ln(1-p)\\) es decreciente y el máximo en \\([0,1]\\) está en \\(p = 0 = \bar{x}\\); el caso \\(y = n\\) es análogo. En todos los casos \\(\hat{p} = \overline{X}\\).

**Ejemplo 3.10 (Poisson y exponencial).** Para \\(X\_i \sim \mathrm{Poisson}(\lambda)\\), \\(\ell(\lambda) = -n\lambda + \sum x\_i \ln\lambda - \sum \ln x\_i!\\) y \\(\hat{\lambda} = \overline{X}\\). Para \\(X\_i \sim \mathrm{Exp}(\lambda)\\), \\(\ell(\lambda) = n\ln\lambda - \lambda\sum x\_i\\), \\(\ell'(\lambda) = n/\lambda - \sum x\_i\\), y \\(\hat{\lambda} = 1/\overline{X}\\). En ambos casos coincide con el estimador por momentos.

**Ejemplo 3.11 (Uniforme).** Para \\(X\_i \sim \mathrm{Unif}(0, \theta)\\),

\\[
L(\theta) = \prod\_{i=1}^n \frac{1}{\theta}\\,\mathbf{1}\\{0 \le x\_i \le \theta\\} = \theta^{-n}\\,\mathbf{1}\\{\theta \ge x\_{(n)}\\},
\\]

suponiendo \\(x\_i \ge 0\\). La verosimilitud es cero para \\(\theta < x\_{(n)}\\) y decreciente para \\(\theta \ge x\_{(n)}\\). El máximo está en \\(\hat{\theta} = X\_{(n)}\\), donde \\(L\\) no es derivable: la ecuación de verosimilitud no sirve aquí. A diferencia de \\(2\overline{X}\\), este estimador nunca contradice los datos. Este ejemplo, en el que el soporte de la distribución depende del parámetro, servirá de contraejemplo en la sección 3.3.

---

## 3.1.3 Máxima verosimilitud con varios parámetros y propiedad de invariancia

Si \\(\theta = (\theta\_1, \dots, \theta\_k)\\), el EMV maximiza \\(\ell\\) en \\(\Theta \subseteq \mathbb{R}^k\\), y las ecuaciones de verosimilitud son \\(\partial \ell/\partial\theta\_j = 0\\), \\(j = 1, \dots, k\\).

**Ejemplo 3.12 (Normal).** Para \\(X\_i \sim \mathcal{N}(\mu, \sigma^2)\\) con ambos parámetros desconocidos, escríbase \\(v = \sigma^2\\):

\\[
\ell(\mu, v) = -\frac{n}{2}\ln(2\pi) - \frac{n}{2}\ln v - \frac{1}{2v}\sum\_{i=1}^n (x\_i - \mu)^2 .
\\]

Para cada \\(v\\) fijo, por el teorema 1.14, \\(\sum (x\_i - \mu)^2\\) es mínima en \\(\mu = \bar{x}\\), de modo que \\(\hat{\mu} = \bar{x}\\) maximiza \\(\ell\\) cualquiera que sea \\(v\\). Queda maximizar el **perfil** \\(\ell(\bar{x}, v) = c - \frac{n}{2}\ln v - \frac{A}{2v}\\), con \\(A = \sum (x\_i - \bar{x})^2\\). Su derivada, \\(-\frac{n}{2v} + \frac{A}{2v^2}\\), se anula en \\(v = A/n\\), es positiva antes y negativa después. Por tanto

\\[
\hat{\mu} = \overline{X}, \qquad \hat{\sigma}^2 = \frac{1}{n}\sum\_{i=1}^n (X\_i - \overline{X})^2 = \frac{n-1}{n}S^2 .
\\]

El EMV de \\(\sigma^2\\) divide entre \\(n\\), no entre \\(n - 1\\). La sección 3.2 compara ambos.

**Ejemplo 3.13 (Gamma: solución numérica).** Para \\(X\_i \sim \mathrm{Gamma}(\alpha, \beta)\\),

\\[
\ell(\alpha, \beta) = n\alpha\ln\beta - n\ln\Gamma(\alpha) + (\alpha - 1)\sum \ln x\_i - \beta\sum x\_i .
\\]

De \\(\partial\ell/\partial\beta = n\alpha/\beta - \sum x\_i = 0\\) se obtiene \\(\beta = \alpha/\bar{x}\\). Sustituyendo en \\(\partial\ell/\partial\alpha = 0\\) queda

\\[
\ln\alpha - \psi(\alpha) = \ln\bar{x} - \frac{1}{n}\sum\_{i=1}^n \ln x\_i,
\\]

donde \\(\psi = \Gamma'/\Gamma\\) es la función digamma. Esta ecuación no tiene solución explícita y se resuelve numéricamente; los estimadores por momentos del ejemplo 3.5 son un buen punto de partida para el algoritmo. El lado derecho es positivo por la desigualdad entre la media aritmética y la geométrica, y el lado izquierdo decrece de \\(+\infty\\) a \\(0\\), de modo que la solución existe y es única (ejercicio 6).

El caso gamma ilustra una situación general: en la mayoría de los modelos de interés práctico, el EMV se calcula con métodos de optimización numérica. El laboratorio muestra cómo hacerlo con `scipy.optimize`.

### Propiedad de invariancia

Con frecuencia interesa estimar una función \\(\tau(\theta)\\) del parámetro: la desviación estándar \\(\sigma = \sqrt{\sigma^2}\\), la probabilidad \\(\mathbb{P}(X > c) = e^{-\lambda c}\\) o el momio \\(p/(1-p)\\). El EMV se comporta de la manera más natural posible.

**Teorema 3.14 (Invariancia del EMV).** Si \\(\hat{\theta}\\) es el EMV de \\(\theta\\) y \\(\tau\\) es una función biyectiva de \\(\Theta\\) en \\(\tau(\Theta)\\), entonces el EMV de \\(\eta = \tau(\theta)\\) es \\(\tau(\hat{\theta})\\).

*Demostración.* Reparametrícese el modelo con \\(\eta\\): la verosimilitud de \\(\eta\\) es \\(L^\*(\eta) = L(\tau^{-1}(\eta))\\). Para todo \\(\eta \in \tau(\Theta)\\),

\\[
L^\*(\eta) = L(\tau^{-1}(\eta)) \le L(\hat{\theta}) = L^\*(\tau(\hat{\theta})),
\\]

de modo que \\(\tau(\hat{\theta})\\) maximiza \\(L^\*\\). \\(\blacksquare\\)

Si \\(\tau\\) no es inyectiva (por ejemplo, \\(\tau(\mu, \sigma^2) = \mu\\)), se define la **verosimilitud inducida** \\(L^\*(\eta) = \sup\\{L(\theta) : \tau(\theta) = \eta\\}\\), y con esa definición el resultado sigue valiendo: \\(\tau(\hat{\theta})\\) maximiza \\(L^\*\\) (ejercicio 7).

**Ejemplo 3.15.** En el modelo normal, el EMV de \\(\sigma\\) es \\(\hat{\sigma} = \sqrt{\frac{1}{n}\sum (X\_i - \overline{X})^2}\\), y el EMV del coeficiente de variación \\(\sigma/\mu\\) es \\(\hat{\sigma}/\overline{X}\\). En el modelo exponencial, el EMV de la probabilidad de supervivencia \\(\mathbb{P}(X > c) = e^{-\lambda c}\\) es \\(e^{-c/\overline{X}}\\).

El método de momentos no tiene esta propiedad en general, y el estimador insesgado (sección 3.2) tampoco: \\(S^2\\) es insesgado para \\(\sigma^2\\), pero \\(S\\) es sesgado para \\(\sigma\\) (ejercicio 10).
