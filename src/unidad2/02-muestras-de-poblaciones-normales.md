# 2.2 Muestras de poblaciones normales

Cuando la población es normal, las distribuciones muestrales de \\(\overline{X}\\) y \\(S^2\\) se conocen exactamente para todo \\(n\\). De ellas se derivan casi todos los intervalos y pruebas clásicos de las Unidades 4 a 7. Las tres distribuciones de esta sección, ji cuadrada, \\(t\\) y \\(F\\), aparecen en el libro de *Probabilidad* (sección 3.5.6) con sus densidades; aquí se deducen con herramientas de una variable. El apéndice E presenta la deducción clásica con el método del jacobiano.

---

## 2.2.1 Distribuciones ji cuadrada, t de Student y F: deducción y propiedades

### La distribución ji cuadrada

**Definición 2.7.** Una variable aleatoria tiene **distribución ji cuadrada con \\(\nu\\) grados de libertad**, \\(\nu > 0\\), si su distribución es \\(\mathrm{Gamma}(\nu/2, 1/2)\\). Se escribe \\(V \sim \chi^2\_\nu\\). Su densidad es

\\[
f\_V(v) = \frac{1}{2^{\nu/2}\\,\Gamma(\nu/2)}\\, v^{\nu/2 - 1} e^{-v/2}, \qquad v > 0,
\\]

y su generadora es \\(M\_V(t) = (1 - 2t)^{-\nu/2}\\) para \\(t < 1/2\\).

**Teorema 2.8.**

1. Si \\(Z \sim \mathcal{N}(0,1)\\), entonces \\(Z^2 \sim \chi^2\_1\\).
2. Si \\(V\_1, \dots, V\_k\\) son independientes y \\(V\_j \sim \chi^2\_{\nu\_j}\\), entonces \\(\sum\_j V\_j \sim \chi^2\_{\nu\_1 + \dots + \nu\_k}\\).
3. En consecuencia, si \\(Z\_1, \dots, Z\_\nu\\) son iid \\(\mathcal{N}(0,1)\\), entonces \\(\sum\_{i=1}^\nu Z\_i^2 \sim \chi^2\_\nu\\).
4. Si \\(V \sim \chi^2\_\nu\\), entonces \\(\mathbb{E}[V] = \nu\\) y \\(\mathrm{Var}(V) = 2\nu\\).

*Demostración.* (1) Para \\(t < 1/2\\),

\\[
M\_{Z^2}(t) = \int\_{-\infty}^{\infty} e^{tz^2}\\, \frac{1}{\sqrt{2\pi}} e^{-z^2/2}\\, dz = \int\_{-\infty}^{\infty} \frac{1}{\sqrt{2\pi}} e^{-(1-2t)z^2/2}\\, dz = (1 - 2t)^{-1/2},
\\]

pues el último integrando es \\((1-2t)^{-1/2}\\) veces la densidad \\(\mathcal{N}(0, (1-2t)^{-1})\\). Por unicidad, \\(Z^2 \sim \chi^2\_1\\). (2) La generadora de la suma es \\(\prod\_j (1-2t)^{-\nu\_j/2} = (1 - 2t)^{-\sum \nu\_j/2}\\). (3) Se sigue de (1) y (2). (4) Son la media \\(\alpha/\beta\\) y la varianza \\(\alpha/\beta^2\\) de la gamma con \\(\alpha = \nu/2\\), \\(\beta = 1/2\\). \\(\blacksquare\\)

La ji cuadrada es asimétrica a la derecha; su asimetría, \\(\sqrt{8/\nu}\\), decrece con \\(\nu\\), y por el teorema central del límite \\((V - \nu)/\sqrt{2\nu} \xrightarrow{d} \mathcal{N}(0,1)\\) cuando \\(\nu \to \infty\\).

### La distribución t de Student

**Definición 2.9.** Si \\(Z \sim \mathcal{N}(0,1)\\) y \\(V \sim \chi^2\_\nu\\) son independientes, la variable

\\[
T = \frac{Z}{\sqrt{V/\nu}}
\\]

tiene **distribución \\(t\\) de Student con \\(\nu\\) grados de libertad**, \\(T \sim t\_\nu\\).

La densidad de \\(T\\) se obtiene sin cambio de variables en dos dimensiones, condicionando en \\(V\\).

**Teorema 2.10 (Densidad de la \\(t\\)).** La densidad de \\(T \sim t\_\nu\\) es

\\[
f\_T(t) = \frac{\Gamma\big(\frac{\nu+1}{2}\big)}{\sqrt{\nu\pi}\\;\Gamma\big(\frac{\nu}{2}\big)} \left(1 + \frac{t^2}{\nu}\right)^{-(\nu+1)/2}, \qquad t \in \mathbb{R}.
\\]

*Demostración.* Por la independencia de \\(Z\\) y \\(V\\) y la ley de probabilidad total para densidades,

\\[
F\_T(t) = \mathbb{P}\big(Z \le t\sqrt{V/\nu}\big) = \int\_0^\infty \Phi\big(t\sqrt{v/\nu}\big)\\, f\_V(v)\\, dv .
\\]

Derivando bajo el signo de integral (lo cual es lícito porque la derivada del integrando, \\(\sqrt{v/\nu}\\,\varphi(t\sqrt{v/\nu}) f\_V(v)\\), está acotada por \\(\sqrt{v/\nu}\\,f\_V(v)/\sqrt{2\pi}\\), que es integrable),

\\[
f\_T(t) = \int\_0^\infty \sqrt{\frac{v}{\nu}}\\; \frac{1}{\sqrt{2\pi}}\\, e^{-t^2 v/(2\nu)}\\; \frac{v^{\nu/2 - 1} e^{-v/2}}{2^{\nu/2}\Gamma(\nu/2)}\\, dv = \frac{1}{\sqrt{2\pi\nu}\\; 2^{\nu/2}\\,\Gamma(\nu/2)} \int\_0^\infty v^{(\nu+1)/2 - 1} e^{-v\\,(1 + t^2/\nu)/2}\\, dv .
\\]

La última integral es la de una densidad gamma sin normalizar, con \\(\alpha = (\nu+1)/2\\) y \\(\beta = (1 + t^2/\nu)/2\\); vale \\(\Gamma(\alpha)/\beta^\alpha\\). Por tanto

\\[
f\_T(t) = \frac{\Gamma\big(\frac{\nu+1}{2}\big)\\, 2^{(\nu+1)/2}}{\sqrt{2\pi\nu}\\; 2^{\nu/2}\\,\Gamma(\nu/2)} \left(1 + \frac{t^2}{\nu}\right)^{-(\nu+1)/2},
\\]

y \\(2^{(\nu+1)/2}/(\sqrt{2}\\, 2^{\nu/2}) = 1\\). \\(\blacksquare\\)

**Proposición 2.11 (Propiedades de la \\(t\\)).** Sea \\(T \sim t\_\nu\\).

1. La densidad es simétrica respecto al cero, con colas más pesadas que la normal: \\(f\_T(t)\\) decae como \\(|t|^{-(\nu+1)}\\).
2. \\(\mathbb{E}[|T|^k] < \infty\\) si y solo si \\(k < \nu\\). En particular, \\(\mathbb{E}[T] = 0\\) para \\(\nu > 1\\) y \\(\mathrm{Var}(T) = \nu/(\nu - 2)\\) para \\(\nu > 2\\).
3. \\(t\_1\\) es la distribución de Cauchy.
4. \\(t\_\nu \xrightarrow{d} \mathcal{N}(0,1)\\) cuando \\(\nu \to \infty\\).

*Demostración.* (1) y (3) se leen en la fórmula de la densidad; para \\(\nu = 1\\), \\(\Gamma(1)/(\sqrt{\pi}\\,\Gamma(1/2)) = 1/\pi\\). (2) \\(|t|^k f\_T(t)\\) se comporta como \\(|t|^{k - \nu - 1}\\) en el infinito, que es integrable si y solo si \\(k - \nu - 1 < -1\\). La media es cero por simetría. Para la varianza, por independencia, \\(\mathbb{E}[T^2] = \nu\\, \mathbb{E}[Z^2]\\, \mathbb{E}[V^{-1}]\\), y \\(\mathbb{E}[V^{-1}] = 1/(\nu - 2)\\) (ejercicio 6). (4) Si \\(V\_\nu = \sum\_{i=1}^\nu Z\_i^2\\), la ley de los grandes números da \\(V\_\nu/\nu \xrightarrow{P} 1\\); por mapeo continuo y Slutsky, \\(Z/\sqrt{V\_\nu/\nu} \xrightarrow{d} Z\\). \\(\blacksquare\\)

### La distribución F

**Definición 2.12.** Si \\(U \sim \chi^2\_{\nu\_1}\\) y \\(V \sim \chi^2\_{\nu\_2}\\) son independientes, la variable

\\[
F = \frac{U/\nu\_1}{V/\nu\_2}
\\]

tiene **distribución \\(F\\) (de Snedecor) con \\(\nu\_1\\) y \\(\nu\_2\\) grados de libertad**, \\(F \sim F\_{\nu\_1, \nu\_2}\\). \\(\nu\_1\\) son los grados de libertad del numerador y \\(\nu\_2\\) los del denominador.

Su densidad, que se obtiene con el mismo método del teorema 2.10 (ejercicio 8), es

\\[
f(x) = \frac{\Gamma\big(\frac{\nu\_1+\nu\_2}{2}\big)}{\Gamma\big(\frac{\nu\_1}{2}\big)\Gamma\big(\frac{\nu\_2}{2}\big)} \left(\frac{\nu\_1}{\nu\_2}\right)^{\nu\_1/2} \frac{x^{\nu\_1/2 - 1}}{\big(1 + \frac{\nu\_1}{\nu\_2}x\big)^{(\nu\_1+\nu\_2)/2}}, \qquad x > 0 .
\\]

**Proposición 2.13 (Propiedades de la \\(F\\)).**

1. Si \\(F \sim F\_{\nu\_1, \nu\_2}\\), entonces \\(1/F \sim F\_{\nu\_2, \nu\_1}\\).
2. Si \\(T \sim t\_\nu\\), entonces \\(T^2 \sim F\_{1, \nu}\\).
3. \\(\mathbb{E}[F] = \nu\_2/(\nu\_2 - 2)\\) para \\(\nu\_2 > 2\\).
4. Con la convención de valores críticos de este libro, \\(F\_{1-\alpha, \nu\_1, \nu\_2} = \dfrac{1}{F\_{\alpha, \nu\_2, \nu\_1}}\\).

*Demostración.* (1) y (2) se siguen de las definiciones, pues \\(Z^2 \sim \chi^2\_1\\). (3) Por independencia, \\(\mathbb{E}[F] = \mathbb{E}[U/\nu\_1]\\,\nu\_2\\,\mathbb{E}[V^{-1}] = \nu\_2/(\nu\_2 - 2)\\). (4) Sea \\(c = F\_{1-\alpha, \nu\_1, \nu\_2}\\), de modo que \\(\mathbb{P}(F > c) = 1 - \alpha\\). Entonces \\(\mathbb{P}(1/F < 1/c) = 1 - \alpha\\), es decir, \\(\mathbb{P}(1/F \ge 1/c) = \alpha\\); como \\(1/F \sim F\_{\nu\_2, \nu\_1}\\) es continua, \\(1/c = F\_{\alpha, \nu\_2, \nu\_1}\\). \\(\blacksquare\\)

La propiedad (4) permitía, cuando se usaban tablas impresas, obtener los valores críticos inferiores a partir de los superiores. Con software basta `stats.f.isf(alpha, nu1, nu2)` para \\(F\_{\alpha, \nu\_1, \nu\_2}\\) y `stats.f.ppf(alpha, nu1, nu2)` para \\(F\_{1-\alpha, \nu\_1, \nu\_2}\\).

La Figura 2.1 reúne las tres familias. La ji cuadrada es asimétrica y su centro se desplaza a la derecha al crecer \\(\nu\\), pues su media es \\(\nu\\). La \\(t\\) es simétrica, con colas más pesadas que las de la normal, que se adelgazan al crecer \\(\nu\\) (proposición 2.11). La \\(F\\), como cociente de ji cuadradas, solo toma valores positivos.

<figure class="figura">
<img src="../img/unidad2/densidades-ji-t-f.svg" alt="Tres paneles de densidades. Ji cuadrada con 1, 2, 4 y 8 grados de libertad: asimétricas a la derecha, con el pico desplazándose a la derecha. t de Student con 1, 3 y 10 grados de libertad junto a la normal estándar discontinua: simétricas, más bajas en el centro y con colas más altas que la normal; la de 10 grados casi coincide con ella. F con (2, 10), (5, 10) y (10, 30) grados de libertad: todas sobre valores positivos, la primera decreciente y las otras con un pico cerca de 1." width="820">
<figcaption><strong>Figura 2.1.</strong> Densidades \(\chi^2_\nu\), \(t_\nu\) y \(F_{\nu_1, \nu_2}\) para varios grados de libertad. En el panel central, la curva discontinua es \(\mathcal{N}(0, 1)\). Generada con <code>graficas/u2_distribuciones.py</code>.</figcaption>
</figure>

---

## 2.2.2 Independencia de la media y la varianza muestrales

El resultado central de esta sección es una propiedad que caracteriza a la distribución normal.

**Teorema 2.14.** Sea \\(X\_1, \dots, X\_n\\) una muestra aleatoria de \\(\mathcal{N}(\mu, \sigma^2)\\), con \\(n \ge 2\\). Entonces:

1. \\(\overline{X}\\) y \\(S^2\\) son independientes;
2. \\(\overline{X} \sim \mathcal{N}(\mu, \sigma^2/n)\\);
3. \\(\dfrac{(n-1)S^2}{\sigma^2} \sim \chi^2\_{n-1}\\).

La demostración usa una rotación del espacio \\(\mathbb{R}^n\\).

**Lema 2.15.** Sea \\(\mathbf{Z} = (Z\_1, \dots, Z\_n)^\top\\) con \\(Z\_i\\) iid \\(\mathcal{N}(0,1)\\), y sea \\(A\\) una matriz ortogonal de \\(n \times n\\) (es decir, \\(A^\top A = I\\)). Entonces las componentes de \\(\mathbf{Y} = A\mathbf{Z}\\) también son iid \\(\mathcal{N}(0,1)\\).

*Demostración.* La generadora conjunta de \\(\mathbf{Z}\\) es \\(\mathbb{E}[e^{\mathbf{s}^\top \mathbf{Z}}] = \prod\_i e^{s\_i^2/2} = e^{\\|\mathbf{s}\\|^2/2}\\). Para \\(\mathbf{Y}\\),

\\[
M\_{\mathbf{Y}}(\mathbf{t}) = \mathbb{E}\big[e^{\mathbf{t}^\top A \mathbf{Z}}\big] = M\_{\mathbf{Z}}(A^\top \mathbf{t}) = e^{\\|A^\top \mathbf{t}\\|^2/2} = e^{\\|\mathbf{t}\\|^2/2},
\\]

porque una matriz ortogonal conserva la norma. Por el teorema 2.3, \\(\mathbf{Y}\\) tiene la misma distribución conjunta que \\(\mathbf{Z}\\). \\(\blacksquare\\)

*Demostración del teorema 2.14.* (El apéndice F da otras dos demostraciones, por cambio de variables en \\(n\\) dimensiones, que no usan el teorema 2.3.) Sea \\(Z\_i = (X\_i - \mu)/\sigma\\), de modo que los \\(Z\_i\\) son iid \\(\mathcal{N}(0,1)\\), \\(\overline{X} = \mu + \sigma\overline{Z}\\) y \\((n-1)S^2 = \sigma^2 \sum\_i (Z\_i - \overline{Z})^2\\).

Sea \\(\mathbf{a}\_1 = (1/\sqrt{n}, \dots, 1/\sqrt{n})\\), que es un vector unitario. Por el proceso de Gram-Schmidt se completa a una base ortonormal \\(\mathbf{a}\_1, \dots, \mathbf{a}\_n\\) de \\(\mathbb{R}^n\\), y sea \\(A\\) la matriz cuyos renglones son esos vectores; \\(A\\) es ortogonal. Por el lema, \\(\mathbf{Y} = A\mathbf{Z}\\) tiene componentes iid \\(\mathcal{N}(0,1)\\). Además:

- \\(Y\_1 = \mathbf{a}\_1^\top \mathbf{Z} = \sqrt{n}\\,\overline{Z}\\);
- como \\(A\\) conserva la norma, \\(\sum\_{i=1}^n Y\_i^2 = \sum\_{i=1}^n Z\_i^2\\), y por la proposición 1.16,

\\[
\sum\_{i=2}^n Y\_i^2 = \sum\_{i=1}^n Z\_i^2 - n\overline{Z}^2 = \sum\_{i=1}^n (Z\_i - \overline{Z})^2 = \frac{(n-1)S^2}{\sigma^2} .
\\]

Así, \\(\overline{X}\\) es función de \\(Y\_1\\) y \\(S^2\\) es función de \\((Y\_2, \dots, Y\_n)\\), que son independientes; esto prueba (1). Como \\(Y\_1 \sim \mathcal{N}(0,1)\\), \\(\overline{X} = \mu + \sigma Y\_1/\sqrt{n} \sim \mathcal{N}(\mu, \sigma^2/n)\\), que es (2). Por el teorema 2.8, la suma de los cuadrados de las \\(n-1\\) normales estándar independientes \\(Y\_2, \dots, Y\_n\\) es \\(\chi^2\_{n-1}\\), que es (3). \\(\blacksquare\\)

Una matriz \\(A\\) explícita con estas propiedades es la **matriz de Helmert**, cuyo renglón \\(k+1\\) (\\(k = 1, \dots, n-1\\)) es

\\[
\frac{1}{\sqrt{k(k+1)}}\\,(\underbrace{1, \dots, 1}\_{k}, -k, 0, \dots, 0).
\\]

La demostración aclara el sentido de los grados de libertad: la suma de cuadrados \\(\sum (X\_i - \overline{X})^2\\) vive en el subespacio de dimensión \\(n - 1\\) ortogonal al vector \\((1, \dots, 1)\\), y en ese subespacio se comporta como la suma de \\(n - 1\\) cuadrados de normales independientes.

> **Una propiedad exclusiva de la normal.** Si \\(X\_1, \dots, X\_n\\) (\\(n \ge 2\\)) son iid y \\(\overline{X}\\) y \\(S^2\\) son independientes, la distribución común es normal (teorema de Geary, 1936; véase Lukacs, 1942). En cualquier otra población, la media y la varianza muestrales son dependientes. Por ejemplo, en una población exponencial las muestras con media grande suelen tener también varianza grande. El laboratorio lo verifica por simulación.

---

## 2.2.3 Distribución de \\((n-1)S^2/\sigma^2\\)

El inciso (3) del teorema 2.14 permite hacer inferencia sobre \\(\sigma^2\\). Como \\(\mathbb{E}[\chi^2\_{n-1}] = n-1\\) y \\(\mathrm{Var}(\chi^2\_{n-1}) = 2(n-1)\\),

\\[
\mathbb{E}[S^2] = \sigma^2, \qquad \mathrm{Var}(S^2) = \frac{2\sigma^4}{n-1} .
\\]

El primer resultado ya se conocía para cualquier población (teorema 2.4); el segundo es propio de la normal. En una población con curtosis en exceso \\(\kappa\\), la varianza de \\(S^2\\) es \\(\sigma^4\left(\frac{2}{n-1} + \frac{\kappa}{n}\right)\\) (ejercicio 10), de modo que los procedimientos basados en la ji cuadrada son sensibles a la falta de normalidad, incluso con muestras grandes.

La consecuencia más importante del teorema 2.14 se obtiene al sustituir \\(\sigma\\) por \\(S\\) en la estandarización de \\(\overline{X}\\).

**Corolario 2.16 (Estadístico \\(t\\)).** Si \\(X\_1, \dots, X\_n\\) es una muestra aleatoria de \\(\mathcal{N}(\mu, \sigma^2)\\), entonces

\\[
T = \frac{\overline{X} - \mu}{S/\sqrt{n}} \sim t\_{n-1} .
\\]

*Demostración.* Se escribe

\\[
T = \frac{(\overline{X} - \mu)/(\sigma/\sqrt{n})}{\sqrt{\dfrac{(n-1)S^2/\sigma^2}{n-1}}} .
\\]

El numerador es \\(\mathcal{N}(0,1)\\), el radicando es una \\(\chi^2\_{n-1}\\) dividida entre sus grados de libertad, y ambos son independientes por el teorema 2.14. Se aplica la definición 2.9. \\(\blacksquare\\)

El parámetro desconocido \\(\sigma\\) se cancela: \\(T\\) depende solo de los datos y de \\(\mu\\). Esta es la idea de **cantidad pivotal** que organiza la Unidad 4. Gosset publicó este resultado en 1908 con el seudónimo *Student*, al estudiar muestras pequeñas en la cervecería Guinness.

**Corolario 2.17 (Cociente de varianzas).** Si \\(X\_1, \dots, X\_{n\_1}\\) es una muestra aleatoria de \\(\mathcal{N}(\mu\_1, \sigma\_1^2)\\) y \\(Y\_1, \dots, Y\_{n\_2}\\) es una muestra aleatoria de \\(\mathcal{N}(\mu\_2, \sigma\_2^2)\\), independiente de la primera, entonces

\\[
\frac{S\_1^2/\sigma\_1^2}{S\_2^2/\sigma\_2^2} \sim F\_{n\_1 - 1,\\, n\_2 - 1} .
\\]

*Demostración.* Por el teorema 2.14, \\((n\_j - 1)S\_j^2/\sigma\_j^2 \sim \chi^2\_{n\_j - 1}\\), y ambas son independientes porque provienen de muestras independientes. Se aplica la definición 2.12. \\(\blacksquare\\)

**Ejemplo 2.18.** Un proceso de llenado produce envases con contenido \\(\mathcal{N}(\mu, \sigma^2)\\). Se toma una muestra de \\(n = 16\\) envases. ¿Cuál es la probabilidad de que la desviación estándar muestral exceda en más de 50 % a la poblacional? Se pide

\\[
\mathbb{P}(S > 1.5\sigma) = \mathbb{P}\Big(\frac{15\\,S^2}{\sigma^2} > 15 \cdot 2.25\Big) = \mathbb{P}(\chi^2\_{15} > 33.75) \approx 0.0037,
\\]

con `stats.chi2.sf(33.75, 15)`. El resultado no depende de \\(\mu\\) ni de \\(\sigma\\).
