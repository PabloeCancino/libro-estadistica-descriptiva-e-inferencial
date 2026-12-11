# 5.1 Elementos de una prueba

Una prueba de hipótesis es una regla para decidir, con los datos, entre dos afirmaciones sobre el parámetro. La teoría que se presenta aquí, debida a Neyman y Pearson (1928-1933), trata esa decisión como un problema de control de errores.

---

## 5.1.1 Hipótesis, región crítica, errores tipo I y II

**Definición 5.1.** Sea \\(\\{f(x;\theta) : \theta \in \Theta\\}\\) un modelo y sea \\(\Theta\_0 \cup \Theta\_1\\) una partición de \\(\Theta\\). La **hipótesis nula** es \\(H\_0 : \theta \in \Theta\_0\\) y la **hipótesis alternativa** es \\(H\_1 : \theta \in \Theta\_1\\). Una hipótesis es **simple** si su conjunto tiene un solo elemento, y **compuesta** en caso contrario.

**Definición 5.2.** Una **prueba** es una regla que, para cada muestra posible \\(\mathbf{x}\\), decide si se rechaza \\(H\_0\\). Se especifica mediante la **región crítica** (o de rechazo) \\(C\\): se rechaza \\(H\_0\\) si y solo si \\(\mathbf{x} \in C\\). Casi siempre la región se describe con un **estadístico de prueba** \\(T(\mathbf{X})\\) y un **valor crítico** \\(c\\), en la forma \\(C = \\{\mathbf{x} : T(\mathbf{x}) > c\\}\\) o similar.

Hay dos maneras de equivocarse:

| | \\(H\_0\\) verdadera | \\(H\_1\\) verdadera |
|---|---|---|
| Se rechaza \\(H\_0\\) | **Error tipo I** | Decisión correcta |
| No se rechaza \\(H\_0\\) | Decisión correcta | **Error tipo II** |

Las hipótesis no son simétricas. La nula representa la situación de referencia (el tratamiento no tiene efecto, el proceso está bajo control, el producto cumple la norma), y la teoría controla primero la probabilidad de rechazarla indebidamente. Por eso «no rechazar \\(H\_0\\)» no equivale a demostrar que es verdadera: puede significar solo que los datos no bastaron para descartarla.

---

## 5.1.2 Función de potencia, nivel de significancia y valor p

**Definición 5.3 (Función de potencia).** La **función de potencia** de una prueba con región crítica \\(C\\) es

\\[
\pi(\theta) = \mathbb{P}\_\theta(\mathbf{X} \in C), \qquad \theta \in \Theta .
\\]

Para \\(\theta \in \Theta\_0\\), \\(\pi(\theta)\\) es la probabilidad de error tipo I; para \\(\theta \in \Theta\_1\\), \\(\pi(\theta)\\) es la probabilidad de rechazar correctamente, y \\(\beta(\theta) = 1 - \pi(\theta)\\) es la probabilidad de error tipo II. La prueba ideal tendría \\(\pi = 0\\) en \\(\Theta\_0\\) y \\(\pi = 1\\) en \\(\Theta\_1\\); con \\(n\\) finito eso es imposible, y reducir un error aumenta el otro.

**Definición 5.4 (Tamaño y nivel).** El **tamaño** de la prueba es \\(\sup\_{\theta \in \Theta\_0} \pi(\theta)\\). Una prueba tiene **nivel de significancia** \\(\alpha\\) si su tamaño es a lo más \\(\alpha\\).

El enfoque de Neyman-Pearson fija \\(\alpha\\) (usualmente 0.05 o 0.01) y, entre las pruebas de nivel \\(\alpha\\), busca la de mayor potencia en \\(\Theta\_1\\).

**Ejemplo 5.5 (Media normal, \\(\sigma\\) conocida).** Sea \\(X\_1, \dots, X\_n\\) una muestra de \\(\mathcal{N}(\mu, \sigma^2)\\) con \\(\sigma\\) conocida, y considérese \\(H\_0 : \mu \le \mu\_0\\) contra \\(H\_1 : \mu > \mu\_0\\). Es natural rechazar cuando \\(\overline{X}\\) es grande, es decir, cuando

\\[
Z = \frac{\overline{X} - \mu\_0}{\sigma/\sqrt{n}} > c .
\\]

Como \\(\overline{X} \sim \mathcal{N}(\mu, \sigma^2/n)\\), la función de potencia es

\\[
\pi(\mu) = \mathbb{P}\_\mu\Big(\frac{\overline{X} - \mu}{\sigma/\sqrt{n}} > c - \frac{\mu - \mu\_0}{\sigma/\sqrt{n}}\Big) = 1 - \Phi\Big(c - \frac{\sqrt{n}\\,(\mu - \mu\_0)}{\sigma}\Big).
\\]

Es creciente en \\(\mu\\), de modo que el tamaño es \\(\pi(\mu\_0) = 1 - \Phi(c)\\). Para nivel \\(\alpha\\) se toma \\(c = z\_\alpha\\). La potencia aumenta con la distancia \\(\mu - \mu\_0\\), con \\(n\\) y con \\(\alpha\\), y disminuye con \\(\sigma\\). Por ejemplo, con \\(\alpha = 0.05\\), \\(\sigma = 10\\), \\(n = 25\\) y una alternativa \\(\mu = \mu\_0 + 5\\), la potencia es \\(1 - \Phi(1.645 - 2.5) = \Phi(0.855) \approx 0.80\\).

La Figura 5.1 dibuja el ejemplo con \\(\sigma/\sqrt{n} = 2\\). A la izquierda, el valor crítico \\(1.645 \cdot 2 = 3.29\\) para \\(\overline{X} - \mu\_0\\) deja un área \\(\alpha = 0.05\\) bajo la densidad de \\(H\_0\\) y un área \\(\beta \approx 0.196\\) bajo la de la alternativa. A la derecha, la función de potencia vale \\(\alpha\\) en \\(\mu = \mu\_0\\) y 0.80 en \\(\mu = \mu\_0 + 5\\); con \\(n = 100\\) crece mucho más rápido.

<figure class="figura">
<img src="../img/unidad5/errores-potencia.svg" alt="Izquierda: dos densidades normales con desviación estándar 2, una centrada en 0 (bajo H0) y otra en 5 (bajo H1), y una línea vertical en el valor crítico 3.29. El área de la densidad de H0 a la derecha de la línea, α = 0.05, está sombreada en naranja; el área de la densidad de H1 a la izquierda, β = 0.196, en azul claro. Derecha: funciones de potencia crecientes para n = 25 y n = 100; ambas valen 0.05 en 0 y la de n = 25 vale 0.804 en 5." width="820">
<figcaption><strong>Figura 5.1.</strong> Ejemplo 5.5 con \(\alpha = 0.05\), \(\sigma = 10\) y \(n = 25\). Izquierda: probabilidades de error tipo I y tipo II para la alternativa \(\mu = \mu_0 + 5\). Derecha: función de potencia para \(n = 25\) y \(n = 100\). Generada con <code>graficas/u5_errores_potencia.py</code>.</figcaption>
</figure>

### El valor p

Fijar \\(\alpha\\) de antemano y reportar solo «se rechaza» o «no se rechaza» desperdicia información: no distingue un resultado que apenas cruza el umbral de uno abrumador. El valor p resume la evidencia en un número.

**Definición 5.6 (Valor p).** Sea una familia de pruebas que rechazan \\(H\_0\\) cuando \\(T(\mathbf{X}) \ge c\\), con \\(T\\) fijo. Si \\(t\_{\text{obs}}\\) es el valor observado del estadístico, el **valor p** es

\\[
p = \sup\_{\theta \in \Theta\_0}\mathbb{P}\_\theta\big(T(\mathbf{X}) \ge t\_{\text{obs}}\big).
\\]

Es la probabilidad, calculada bajo \\(H\_0\\) (en su caso más desfavorable), de obtener un estadístico al menos tan extremo como el observado.

Equivalentemente, el valor p es el menor nivel de significancia con el que los datos observados conducen al rechazo: la prueba de nivel \\(\alpha\\) rechaza \\(H\_0\\) si y solo si \\(p \le \alpha\\). Valores pequeños indican que los datos serían poco usuales si \\(H\_0\\) fuera cierta.

**Proposición 5.7.** Si \\(H\_0\\) es simple y \\(T\\) tiene distribución continua \\(F\_0\\) bajo \\(H\_0\\), el valor p \\(P = 1 - F\_0(T)\\) tiene distribución \\(\mathrm{Unif}(0,1)\\) bajo \\(H\_0\\).

*Demostración.* Por la proposición 2.24, \\(F\_0(T) \sim \mathrm{Unif}(0,1)\\) bajo \\(H\_0\\), y también \\(1 - F\_0(T)\\). \\(\blacksquare\\)

En consecuencia, bajo \\(H\_0\\) se cumple \\(\mathbb{P}(P \le \alpha) = \alpha\\) para todo \\(\alpha\\), que es justamente el control del error tipo I. Bajo la alternativa, la distribución de \\(P\\) se concentra cerca del cero, tanto más cuanto mayor es la potencia.

La Figura 5.2 lo muestra con la prueba del ejemplo 5.5. A la izquierda, el valor p de un estadístico observado \\(z = 2.1\\) es el área de la cola superior, 0.018. En los otros dos paneles están las probabilidades exactas de que el valor p caiga en cada intervalo de ancho 0.05. Bajo \\(H\_0\\) todas valen 0.05, como asegura la proposición 5.7; bajo la alternativa \\(\mu = \mu\_0 + 5\\), la primera vale 0.804, que es la potencia del ejemplo.

<figure class="figura">
<img src="../img/unidad5/valor-p.svg" alt="Tres paneles. Izquierda: densidad normal estándar con la cola a la derecha de z = 2.1 sombreada; su área es p = 0.018. Centro: veinte barras de igual altura, 0.05, para los intervalos del valor p entre 0 y 1 bajo H0. Derecha: bajo la alternativa, la primera barra, valores p entre 0 y 0.05, mide 0.804 y las demás son muy bajas y decrecientes." width="820">
<figcaption><strong>Figura 5.2.</strong> El valor p en la prueba del ejemplo 5.5 (\(\sigma = 10\), \(n = 25\)). Izquierda: valor p como área de cola bajo \(H_0\). Centro y derecha: probabilidad de que el valor p caiga en cada intervalo de ancho 0.05, bajo \(H_0\) y bajo \(\mu = \mu_0 + 5\); las barras son exactas, no simuladas. Generada con <code>graficas/u5_valor_p.py</code>.</figcaption>
</figure>

**Lo que el valor p no es.** La Asociación Estadounidense de Estadística (Wasserstein y Lazar, 2016) resumió los errores de interpretación más comunes:

1. El valor p **no** es la probabilidad de que \\(H\_0\\) sea verdadera, ni la probabilidad de que los datos se deban al azar. Se calcula **suponiendo** \\(H\_0\\); no le asigna probabilidad.
2. Un valor p pequeño no indica que el efecto sea grande o importante. Con \\(n\\) muy grande, diferencias insignificantes en la práctica producen valores p minúsculos. Por eso conviene reportar siempre una estimación con su intervalo de confianza.
3. Un valor p grande no demuestra que \\(H\_0\\) sea cierta; puede reflejar poca potencia.
4. El umbral 0.05 es una convención. Las conclusiones no deberían cambiar de manera drástica porque el valor p sea 0.049 o 0.051.

**Pruebas bilaterales.** Para \\(H\_0 : \mu = \mu\_0\\) contra \\(H\_1 : \mu \ne \mu\_0\\), en el ejemplo 5.5 se rechaza cuando \\(|Z| > z\_{\alpha/2}\\), y el valor p es \\(2\big(1 - \Phi(|z\_{\text{obs}}|)\big)\\). Para estadísticos con distribución asimétrica (ji cuadrada, \\(F\\)) el valor p bilateral usual es el doble de la menor de las dos colas.
