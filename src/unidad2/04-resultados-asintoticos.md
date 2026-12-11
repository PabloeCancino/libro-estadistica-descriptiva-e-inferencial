# 2.4 Resultados asintóticos

Las distribuciones exactas de las secciones anteriores exigen conocer la forma de la población. Cuando no se conoce, o cuando el cálculo exacto es intratable, se recurre a aproximaciones válidas para \\(n\\) grande. Esta sección reúne las tres herramientas que se usan en el resto del libro: el teorema central del límite, el método delta y la simulación.

---

## 2.4.1 Teorema central del límite y aproximación normal

El teorema central del límite, demostrado en el libro de *Probabilidad* (sección 5.4), afirma que si \\(X\_1, X\_2, \dots\\) son iid con media \\(\mu\\) y varianza \\(0 < \sigma^2 < \infty\\),

\\[
\frac{\overline{X}\_n - \mu}{\sigma/\sqrt{n}} \xrightarrow{d} \mathcal{N}(0,1).
\\]

Para la estadística, el teorema se lee como una **aproximación**: para \\(n\\) grande, \\(\overline{X}\_n\\) tiene distribución aproximadamente \\(\mathcal{N}(\mu, \sigma^2/n)\\), sea cual sea la población. Se escribe \\(\overline{X}\_n \overset{\cdot}{\sim} \mathcal{N}(\mu, \sigma^2/n)\\).

En la práctica \\(\sigma\\) es desconocida. El siguiente resultado justifica sustituirla por \\(S\\), y es la base de todos los procedimientos para muestras grandes.

**Teorema 2.26.** Si \\(X\_1, X\_2, \dots\\) son iid con media \\(\mu\\) y varianza \\(0 < \sigma^2 < \infty\\), entonces

1. \\(S\_n^2 \xrightarrow{P} \sigma^2\\) y \\(S\_n \xrightarrow{P} \sigma\\);
2. \\(\dfrac{\overline{X}\_n - \mu}{S\_n/\sqrt{n}} \xrightarrow{d} \mathcal{N}(0,1)\\).

*Demostración.* (1) Se tiene

\\[
S\_n^2 = \frac{n}{n-1}\Big(\frac{1}{n}\sum\_{i=1}^n X\_i^2 - \overline{X}\_n^2\Big).
\\]

Por la ley de los grandes números, \\(\frac{1}{n}\sum X\_i^2 \xrightarrow{P} \mathbb{E}[X^2] = \sigma^2 + \mu^2\\) y \\(\overline{X}\_n \xrightarrow{P} \mu\\); por mapeo continuo, \\(\overline{X}\_n^2 \xrightarrow{P} \mu^2\\), y como \\(n/(n-1) \to 1\\), \\(S\_n^2 \xrightarrow{P} \sigma^2\\). La raíz cuadrada es continua, de modo que \\(S\_n \xrightarrow{P} \sigma\\). (2) Se escribe

\\[
\frac{\overline{X}\_n - \mu}{S\_n/\sqrt{n}} = \frac{\sigma}{S\_n} \cdot \frac{\overline{X}\_n - \mu}{\sigma/\sqrt{n}} .
\\]

El primer factor tiende en probabilidad a 1 por (1) y mapeo continuo; el segundo converge en distribución a \\(\mathcal{N}(0,1)\\). Se concluye por el teorema de Slutsky. \\(\blacksquare\\)

Para poblaciones normales, el cociente del inciso (2) tiene distribución \\(t\_{n-1}\\) exacta (corolario 2.16), y el teorema es coherente con la proposición 2.11: \\(t\_{n-1} \to \mathcal{N}(0,1)\\).

**Aproximación normal para proporciones.** Si \\(X\_i \sim \mathrm{Bernoulli}(p)\\), el teorema central del límite da \\(\hat{p} \overset{\cdot}{\sim} \mathcal{N}(p, p(1-p)/n)\\), que es la aproximación de De Moivre-Laplace a la binomial. Una regla práctica usual es exigir \\(np \ge 10\\) y \\(n(1-p) \ge 10\\). Para probabilidades de la forma \\(\mathbb{P}(n\hat{p} \le k)\\) con \\(k\\) entero, la **corrección por continuidad** sustituye \\(k\\) por \\(k + 1/2\\) y mejora notablemente la aproximación con \\(n\\) moderado.

**¿Qué tan grande debe ser \\(n\\)?** No hay una respuesta universal. La velocidad de convergencia depende de la asimetría de la población: la cota de Berry-Esseen garantiza que

\\[
\sup\_x \left|\mathbb{P}\Big(\frac{\overline{X}\_n - \mu}{\sigma/\sqrt{n}} \le x\Big) - \Phi(x)\right| \le \frac{C\\, \mathbb{E}|X - \mu|^3}{\sigma^3 \sqrt{n}},
\\]

con una constante \\(C < 0.48\\). Para poblaciones simétricas la aproximación suele ser buena con \\(n \approx 15\\); para poblaciones muy asimétricas, como la exponencial del ejemplo 2.6, puede requerir \\(n\\) de varias decenas, y más aún en las colas. La regla escolar de «\\(n \ge 30\\)» no tiene fundamento general.

La Figura 2.2 lo muestra con la población exponencial de media 4 del ejemplo 2.6. Con \\(n = 5\\) el histograma de las medias simuladas todavía está cargado hacia la izquierda de la curva normal; con \\(n = 30\\) la aproximación es buena en el centro, aunque la cola derecha sigue un poco más larga que la normal.

<figure class="figura">
<img src="../img/unidad2/tcl-exponencial.svg" alt="Tres histogramas de medias muestrales simuladas con la curva normal del teorema central del límite encima. Con n = 1 el histograma tiene la forma decreciente de la exponencial y la curva normal no se le parece. Con n = 5 el histograma es asimétrico, con el pico a la izquierda del de la curva. Con n = 30 el histograma casi coincide con la curva normal centrada en 4." width="780">
<figcaption><strong>Figura 2.2.</strong> Distribución de \(\overline{X}_n\) para muestras de una exponencial de media 4, con 10 000 muestras simuladas (semilla 244) para cada \(n\). La curva es la aproximación \(\mathcal{N}(4, 16/n)\). Generada con <code>graficas/u2_tcl.py</code>.</figcaption>
</figure>

---

## 2.4.2 Método delta

Con frecuencia interesa una función del parámetro, como \\(1/\mu\\), \\(\log p\\) o \\(p/(1-p)\\), y se estima con la misma función del estadístico. El método delta transfiere la normalidad asintótica a través de funciones derivables.

**Teorema 2.27 (Método delta).** Sea \\(Y\_n\\) una sucesión de variables aleatorias tal que

\\[
\sqrt{n}\\,(Y\_n - \theta) \xrightarrow{d} \mathcal{N}(0, \tau^2),
\\]

y sea \\(g\\) una función derivable en \\(\theta\\) con \\(g'(\theta) \ne 0\\). Entonces

\\[
\sqrt{n}\\,\big(g(Y\_n) - g(\theta)\big) \xrightarrow{d} \mathcal{N}\big(0,\ g'(\theta)^2\\, \tau^2\big).
\\]

*Demostración.* Primero, \\(Y\_n \xrightarrow{P} \theta\\): en efecto, \\(Y\_n - \theta = n^{-1/2}\cdot\sqrt{n}(Y\_n - \theta)\\), y por Slutsky el producto converge en distribución a \\(0 \cdot \mathcal{N}(0,\tau^2) = 0\\); la convergencia en distribución a una constante equivale a convergencia en probabilidad.

Defínase \\(h(y) = \dfrac{g(y) - g(\theta)}{y - \theta}\\) para \\(y \ne \theta\\) y \\(h(\theta) = g'(\theta)\\). Por la definición de derivada, \\(h\\) es continua en \\(\theta\\), y para todo \\(y\\) se cumple \\(g(y) - g(\theta) = h(y)(y - \theta)\\). Entonces

\\[
\sqrt{n}\\,\big(g(Y\_n) - g(\theta)\big) = h(Y\_n)\cdot \sqrt{n}\\,(Y\_n - \theta).
\\]

Por mapeo continuo, \\(h(Y\_n) \xrightarrow{P} g'(\theta)\\), y por Slutsky el producto converge en distribución a \\(g'(\theta)\\,\mathcal{N}(0, \tau^2) = \mathcal{N}(0, g'(\theta)^2\tau^2)\\). \\(\blacksquare\\)

En la práctica el resultado se usa como aproximación:

\\[
g(Y\_n) \overset{\cdot}{\sim} \mathcal{N}\Big(g(\theta),\ \frac{g'(\theta)^2\\,\tau^2}{n}\Big).
\\]

Es la versión probabilística de la linealización \\(g(y) \approx g(\theta) + g'(\theta)(y - \theta)\\): cerca de \\(\theta\\), \\(g\\) es casi lineal, y una transformación lineal de una normal es normal.

**Ejemplo 2.28 (Recíproco de la media exponencial).** Si \\(X\_i \sim \mathrm{Exp}(\lambda)\\), entonces \\(\mu = 1/\lambda\\), \\(\sigma^2 = 1/\lambda^2\\) y \\(\sqrt{n}(\overline{X}\_n - 1/\lambda) \xrightarrow{d} \mathcal{N}(0, 1/\lambda^2)\\). Para estimar la tasa \\(\lambda = g(\mu)\\) con \\(g(y) = 1/y\\) se usa \\(1/\overline{X}\_n\\). Como \\(g'(y) = -1/y^2\\), \\(g'(1/\lambda)^2 = \lambda^4\\), y

\\[
\sqrt{n}\\,\Big(\frac{1}{\overline{X}\_n} - \lambda\Big) \xrightarrow{d} \mathcal{N}(0, \lambda^2).
\\]

Este estimador reaparece en la Unidad 3 como estimador de máxima verosimilitud de \\(\lambda\\).

**Ejemplo 2.29 (Momio).** Si \\(\hat{p}\\) es la proporción muestral, el momio estimado es \\(g(\hat{p}) = \hat{p}/(1 - \hat{p})\\). Con \\(g'(p) = 1/(1-p)^2\\) y \\(\tau^2 = p(1-p)\\),

\\[
\frac{\hat{p}}{1-\hat{p}} \overset{\cdot}{\sim} \mathcal{N}\Big(\frac{p}{1-p},\ \frac{p}{n(1-p)^3}\Big).
\\]

**Transformaciones estabilizadoras de la varianza.** En los ejemplos anteriores la varianza asintótica depende del parámetro desconocido. A veces conviene elegir \\(g\\) de modo que no dependa: si \\(\tau^2 = \tau^2(\theta)\\), basta que \\(g'(\theta) = c/\tau(\theta)\\). Para la proporción, \\(\tau^2 = p(1-p)\\), y

\\[
g(p) = \arcsin\sqrt{p}, \qquad g'(p) = \frac{1}{2\sqrt{p(1-p)}}, \qquad \sqrt{n}\big(\arcsin\sqrt{\hat{p}} - \arcsin\sqrt{p}\big) \xrightarrow{d} \mathcal{N}\big(0, \tfrac{1}{4}\big).
\\]

Para la media de una Poisson, \\(\tau^2 = \lambda\\) y la transformación es \\(g(\lambda) = \sqrt{\lambda}\\), con varianza asintótica \\(1/4\\) (ejercicio 16).

---

## 2.4.3 Simulación de distribuciones muestrales

Cuando no se dispone de la distribución exacta y no se confía en la aproximación asintótica, la distribución muestral de un estadístico puede aproximarse por **simulación de Monte Carlo**:

1. Fijar la distribución de la población \\(F\\) y el tamaño \\(n\\).
2. Para \\(b = 1, \dots, B\\): generar una muestra \\(x\_1^{(b)}, \dots, x\_n^{(b)}\\) de \\(F\\) y calcular \\(t^{(b)} = t(x\_1^{(b)}, \dots, x\_n^{(b)})\\).
3. Usar la distribución empírica de \\(t^{(1)}, \dots, t^{(B)}\\) como aproximación de la distribución muestral de \\(T\\).

La justificación es la ley de los grandes números aplicada a las \\(B\\) réplicas, que son iid con la distribución de \\(T\\). Para cualquier conjunto \\(A\\),

\\[
\hat{P}\_B(A) = \frac{1}{B}\sum\_{b=1}^B \mathbf{1}\\{t^{(b)} \in A\\} \xrightarrow{\text{c.s.}} \mathbb{P}(T \in A) \quad (B \to \infty),
\\]

y por el teorema central del límite el error de Monte Carlo es del orden de

\\[
\sqrt{\frac{\mathbb{P}(T \in A)\\,\big(1 - \mathbb{P}(T \in A)\big)}{B}} \le \frac{1}{2\sqrt{B}} .
\\]

Con \\(B = 10\\,000\\) réplicas, una probabilidad se estima con error estándar a lo más de 0.005. El tamaño \\(n\\) de cada muestra es parte del problema que se estudia; el número \\(B\\) de réplicas es una decisión del analista, y puede hacerse tan grande como el tiempo de cómputo lo permita.

Hay que distinguir bien los dos niveles. \\(n\\) es el tamaño de la muestra cuyo estadístico se estudia; \\(B\\) es el número de veces que se repite el experimento en la computadora. Confundirlos es el error más común al programar una simulación.

La simulación se usa a lo largo del libro para:

- verificar resultados teóricos, como el teorema 2.14 o el método delta;
- evaluar la calidad de una aproximación asintótica para un \\(n\\) concreto;
- estudiar el sesgo y la varianza de estimadores cuya distribución no tiene forma cerrada (Unidad 3);
- calcular el nivel real y la potencia de una prueba cuando no se cumplen sus supuestos (Unidades 5 y 6).

El laboratorio de esta unidad presenta las técnicas de programación necesarias, con operaciones vectorizadas de NumPy que generan las \\(B\\) muestras de una sola vez.
