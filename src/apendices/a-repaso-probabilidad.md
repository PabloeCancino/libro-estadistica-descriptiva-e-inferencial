# A. Resultados de Probabilidad que se usan en el libro

Este apéndice reúne, sin demostración, los resultados del curso de Probabilidad (CBIMAT-234) en los que se apoya este libro. Cada uno lleva entre paréntesis el número con que aparece en el libro de *Probabilidad*, donde se demuestra, y una nota sobre dónde se usa aquí. La sección 2.1.1 contiene un repaso más breve, con la tabla de generadoras de las familias más comunes; la tabla completa de distribuciones está en el apéndice B.

---

## A.1 Variables y vectores aleatorios

**Función cuantil** (Definición 3.12). Para \\(p \in (0,1)\\), \\(Q\_X(p) = \inf\\{x \in \mathbb{R} : F\_X(x) \ge p\\}\\). Se cumple \\(Q\_X(p) \le x\\) si y solo si \\(p \le F\_X(x)\\). Si \\(U \sim \mathrm{Unif}(0,1)\\), entonces \\(Q\_X(U)\\) tiene distribución \\(F\_X\\); es el método de la transformada inversa. *Uso:* convención de cuantiles (Notación), proposiciones 2.24 y 6.13.

**Independencia** (Teorema 3.17). Las variables \\(X\\) e \\(Y\\) son independientes si y solo si \\(F\_{X,Y}(x,y) = F\_X(x)F\_Y(y)\\) para todo \\((x,y)\\); en el caso continuo, si y solo si la densidad conjunta se factoriza como \\(f\_{X,Y}(x,y) = g(x)h(y)\\). Funciones de variables independientes son independientes. *Uso:* definición de muestra aleatoria (2.1) y apéndices E y F.

**Fórmula de convolución** (Teorema 3.20). Si \\(X\\) e \\(Y\\) son continuas e independientes,

\\[
f\_{X+Y}(u) = \int\_{-\infty}^{\infty} f\_X(u - v)\\, f\_Y(v)\\, dv .
\\]

*Uso:* alternativa a las generadoras para sumas de variables independientes.

**Cambio de variables** (Teorema 3.19). La versión para \\(k\\) variables se enuncia en el apéndice E (teorema E.1). En el texto principal se evita, de acuerdo con el programa.

---

## A.2 Esperanza, varianza y covarianza

**Ley del estadístico inconsciente** (Teorema 4.2). \\(\mathbb{E}[g(X)] = \int g(x) f\_X(x)\\, dx\\) en el caso continuo, y \\(\sum\_x g(x)p\_X(x)\\) en el discreto, siempre que la serie o la integral converja absolutamente.

**Linealidad** (Teorema 4.3) y **producto de independientes** (Teorema 4.5). \\(\mathbb{E}[aX + bY] = a\\,\mathbb{E}[X] + b\\,\mathbb{E}[Y]\\); si \\(X\\) e \\(Y\\) son independientes e integrables, \\(\mathbb{E}[XY] = \mathbb{E}[X]\\,\mathbb{E}[Y]\\).

**Varianza de una combinación lineal** (Teorema 4.12).

\\[
\mathrm{Var}\Big(\sum\_{i=1}^n a\_i X\_i\Big) = \sum\_{i=1}^n a\_i^2\\, \mathrm{Var}(X\_i) + 2\sum\_{i<j} a\_i a\_j\\, \mathrm{Cov}(X\_i, X\_j) .
\\]

*Uso:* teorema 2.4, proposiciones 7.5 y 7.10, y casi todos los cálculos de error estándar.

**Desigualdad de Cauchy-Schwarz** (Teorema 4.14). \\(\big(\mathbb{E}[XY]\big)^2 \le \mathbb{E}[X^2]\\,\mathbb{E}[Y^2]\\), con igualdad si y solo si una de las variables es casi seguramente múltiplo de la otra. En consecuencia, \\(\lvert \mathrm{Cov}(X,Y) \rvert \le \sqrt{\mathrm{Var}(X)\\,\mathrm{Var}(Y)}\\) y \\(\lvert \rho(X,Y) \rvert \le 1\\) (Corolario 4.15). *Uso:* cota de Cramér-Rao (sección 3.3.2) y teorema 1.29.

---

## A.3 Esperanza condicional

**Propiedad de la torre** (Teorema 4.18). Si \\(\mathbb{E}\lvert X \rvert < \infty\\), entonces \\(\mathbb{E}\big[\mathbb{E}[X \mid Y]\big] = \mathbb{E}[X]\\).

**Predicción óptima** (Teorema 4.19). Si \\(\mathbb{E}[X^2] < \infty\\), entre todas las funciones \\(g(Y)\\) con segundo momento finito, \\(\mathbb{E}[X \mid Y]\\) minimiza \\(\mathbb{E}\big[(X - g(Y))^2\big]\\).

**Ley de la varianza total** (Teorema 4.21).

\\[
\mathrm{Var}(X) = \mathbb{E}\big[\mathrm{Var}(X \mid Y)\big] + \mathrm{Var}\big(\mathbb{E}[X \mid Y]\big) .
\\]

*Uso:* la propiedad de la torre sostiene la deducción de las densidades \\(t\\) y \\(F\\) por condicionamiento (sección 2.2.1); la varianza total, el teorema de Rao-Blackwell (sección 3.3.1 y ejercicio 15 de la Unidad 3).

---

## A.4 Funciones generadoras

**Momentos** (Teorema 4.24). Si \\(M\_X(t) = \mathbb{E}[e^{tX}]\\) es finita en un intervalo \\((-h, h)\\), entonces \\(X\\) tiene momentos de todos los órdenes y \\(M\_X^{(k)}(0) = \mathbb{E}[X^k]\\).

**Sumas de independientes.** Si \\(X\_1, \dots, X\_n\\) son independientes, \\(M\_{X\_1 + \dots + X\_n}(t) = \prod\_{i=1}^n M\_{X\_i}(t)\\).

**Unicidad** (Teorema 4.26). Si \\(M\_X\\) y \\(M\_Y\\) son finitas y coinciden en un intervalo abierto que contiene al cero, \\(X\\) e \\(Y\\) tienen la misma distribución. *Uso:* teorema 2.8 (propiedades de la ji cuadrada), distribución de \\(\overline{X}\\) en poblaciones normales. La versión multivariada (teorema 2.3) se admite en el texto; su origen se comenta en el apéndice F.

---

## A.5 Desigualdades

**Márkov** (Teorema 5.1). Si \\(X \ge 0\\) y \\(a > 0\\), entonces \\(\mathbb{P}(X \ge a) \le \mathbb{E}[X]/a\\).

**Chebyshev** (Teorema 5.2). Si \\(X\\) tiene media \\(\mu\\) y varianza \\(\sigma^2\\) finita y positiva, entonces para todo \\(k > 0\\),

\\[
\mathbb{P}\big(\lvert X - \mu \rvert \ge k\sigma\big) \le \frac{1}{k^2} .
\\]

Se exige \\(\sigma > 0\\): si \\(\sigma = 0\\), \\(X = \mu\\) casi seguramente, el evento \\(\lvert X - \mu \rvert \ge 0\\) tiene probabilidad 1 y la cota falla para \\(k > 1\\). *Uso:* versión para datos (proposición 1.17). La desigualdad de Márkov aplicada al error cuadrático da la consistencia de los estimadores cuyo ECM tiende a cero (sección 3.2.2).

**Jensen** (Teorema 5.5). Si \\(g\\) es convexa y \\(X\\) y \\(g(X)\\) son integrables, entonces \\(g\big(\mathbb{E}[X]\big) \le \mathbb{E}\big[g(X)\big]\\). *Uso:* con \\(g(x) = x^2\\) se obtiene \\(\mathbb{E}[S] \le \sigma\\): \\(S\\) subestima en promedio a \\(\sigma\\) aunque \\(S^2\\) sea insesgado (ejercicio 10 de la Unidad 3).

---

## A.6 Convergencia y teoremas límite

**Modos de convergencia** (Definiciones 5.8 y 5.10). \\(X\_n \xrightarrow{P} X\\) si \\(\mathbb{P}(\lvert X\_n - X \rvert > \varepsilon) \to 0\\) para todo \\(\varepsilon > 0\\); \\(X\_n \xrightarrow{d} X\\) si \\(F\_{X\_n}(x) \to F\_X(x)\\) en cada punto de continuidad de \\(F\_X\\).

**Jerarquía** (Teoremas 5.11 y 5.12). La convergencia en probabilidad implica la convergencia en distribución. Si el límite es una constante \\(c\\), las dos son equivalentes.

**Teorema de Slutsky** (Teorema 5.13). Si \\(X\_n \xrightarrow{d} X\\) e \\(Y\_n \xrightarrow{P} c\\), con \\(c\\) constante, entonces \\(X\_n + Y\_n \xrightarrow{d} X + c\\), \\(X\_n Y\_n \xrightarrow{d} cX\\) y, si \\(c \ne 0\\), \\(X\_n/Y\_n \xrightarrow{d} X/c\\). *Uso:* teorema 2.26 y todos los procedimientos asintóticos de las unidades 4 y 5.

**Mapeo continuo** (Teorema 5.14). Si \\(g\\) es continua, la convergencia casi segura, en probabilidad y en distribución de \\(X\_n\\) a \\(X\\) se conserva para \\(g(X\_n)\\) y \\(g(X)\\).

**Leyes de los grandes números** (Teoremas 5.16 a 5.18). Si \\(X\_1, X\_2, \dots\\) son iid con \\(\mathbb{E}\lvert X\_1 \rvert < \infty\\) y media \\(\mu\\), entonces \\(\overline{X}\_n \to \mu\\) en probabilidad (Khinchin) y casi seguramente (Kolmogórov). *Uso:* consistencia de los estimadores por momentos y de \\(S\_n^2\\).

**Teorema central del límite** (Teorema 5.19, Lindeberg-Lévy). Si \\(X\_1, X\_2, \dots\\) son iid con media \\(\mu\\) y varianza \\(0 < \sigma^2 < \infty\\),

\\[
\frac{\overline{X}\_n - \mu}{\sigma/\sqrt{n}} \xrightarrow{d} \mathcal{N}(0,1) .
\\]

*Uso:* sección 2.4 y, a través de ella, los intervalos y pruebas para muestras grandes, la normalidad asintótica del EMV y las pruebas ji cuadrada de la Unidad 6.

> **Nota sobre la numeración.** Los números entre paréntesis corresponden a la edición del libro de *Probabilidad* publicada en noviembre de 2026. Si ese libro se reorganiza, este apéndice debe actualizarse.
