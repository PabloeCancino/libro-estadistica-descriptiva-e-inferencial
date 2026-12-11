# 4.1 Cantidades pivotales

Un estimador puntual da un solo número y no dice cuán lejos puede estar del parámetro. Un intervalo de confianza acompaña la estimación con una medida de su precisión, calibrada con la distribución muestral.

---

## 4.1.1 Construcción de intervalos de confianza e interpretación del nivel de confianza

**Definición 4.1 (Intervalo de confianza).** Sea \\(X\_1, \dots, X\_n\\) una muestra de \\(f(x;\theta)\\) y sean \\(L = L(X\_1, \dots, X\_n)\\) y \\(U = U(X\_1, \dots, X\_n)\\) estadísticos con \\(L \le U\\). El intervalo aleatorio \\([L, U]\\) es un **intervalo de confianza de nivel \\(1 - \alpha\\)** para \\(\theta\\) si

\\[
\mathbb{P}\_\theta(L \le \theta \le U) \ge 1 - \alpha \qquad \text{para todo } \theta \in \Theta .
\\]

La probabilidad \\(\mathbb{P}\_\theta(L \le \theta \le U)\\) es la **probabilidad de cobertura**, y su ínfimo sobre \\(\Theta\\) es el **coeficiente de confianza**. Con los datos observados se obtiene un intervalo numérico \\([l, u]\\), al que también se llama intervalo de confianza.

**Interpretación.** La probabilidad de la definición se refiere al intervalo **aleatorio**, antes de observar los datos: si el procedimiento se repitiera con muchas muestras independientes, una proporción de al menos \\(1-\alpha\\) de los intervalos obtenidos contendría a \\(\theta\\). Una vez calculado, el intervalo \\([l, u]\\) contiene o no contiene a \\(\theta\\), y no tiene sentido decir que lo contiene «con probabilidad 0.95», porque \\(\theta\\) es una constante. La confianza es una propiedad del método, no de un intervalo particular. El laboratorio ilustra esta lectura simulando cien intervalos.

La Figura 4.1 reproduce esa simulación. Siete de los cien intervalos no contienen a \\(\mu = 50\\), cerca de los cinco que se esperan, y nada en un intervalo particular indica si es de los que fallan.

<figure class="figura">
<img src="../img/unidad4/cobertura-intervalos.svg" alt="Cien segmentos horizontales apilados, uno por muestra, con una línea vertical discontinua en mu = 50. Noventa y tres segmentos azules cruzan la línea; siete segmentos naranjas, los de las muestras 6, 19, 21, 26, 68, 76 y 88, quedan completamente a un lado." width="520">
<figcaption><strong>Figura 4.1.</strong> Intervalos \(t\) de 95 % para \(\mu\) calculados con cien muestras de tamaño 15 de \(\mathcal{N}(50, 10^2)\), las mismas de la práctica 4.1 (semilla 244). En naranja, los que no contienen a \(\mu\). Generada con <code>graficas/u4_intervalos.py</code>.</figcaption>
</figure>

### Cantidades pivotales

La manera más general de construir intervalos exactos parte de una función de los datos y del parámetro cuya distribución no depende del parámetro.

**Definición 4.2 (Cantidad pivotal).** Una **cantidad pivotal** (o pivote) es una variable aleatoria \\(Q = q(X\_1, \dots, X\_n; \theta)\\) cuya distribución es la misma para todo \\(\theta \in \Theta\\).

Un pivote no es un estadístico, porque depende de \\(\theta\\); pero su distribución es conocida. Ya se conocen varios:

| Modelo | Pivote | Distribución |
|---|---|---|
| \\(\mathcal{N}(\mu, \sigma^2)\\), \\(\sigma\\) conocida | \\(\dfrac{\overline{X} - \mu}{\sigma/\sqrt{n}}\\) | \\(\mathcal{N}(0,1)\\) |
| \\(\mathcal{N}(\mu, \sigma^2)\\) | \\(\dfrac{\overline{X} - \mu}{S/\sqrt{n}}\\) | \\(t\_{n-1}\\) |
| \\(\mathcal{N}(\mu, \sigma^2)\\) | \\(\dfrac{(n-1)S^2}{\sigma^2}\\) | \\(\chi^2\_{n-1}\\) |
| \\(\mathrm{Exp}(\lambda)\\) | \\(2\lambda\sum X\_i\\) | \\(\chi^2\_{2n}\\) |
| \\(\mathrm{Unif}(0,\theta)\\) | \\(X\_{(n)}/\theta\\) | densidad \\(n u^{n-1}\\) en \\((0,1)\\) |

El pivote exponencial se obtiene de la proposición 2.5: \\(\sum X\_i \sim \mathrm{Gamma}(n, \lambda)\\), de modo que \\(2\lambda\sum X\_i \sim \mathrm{Gamma}(n, 1/2) = \chi^2\_{2n}\\). El uniforme, del teorema 2.20: \\(\mathbb{P}(X\_{(n)}/\theta \le u) = u^n\\).

**El método del pivote.** Sea \\(Q\\) un pivote y sean \\(a < b\\) constantes tales que \\(\mathbb{P}(a \le Q \le b) = 1 - \alpha\\); existen porque la distribución de \\(Q\\) es conocida. Si para cada muestra el conjunto

\\[
\\{\theta \in \Theta : a \le q(\mathbf{X}; \theta) \le b\\}
\\]

es un intervalo \\([L(\mathbf{X}), U(\mathbf{X})]\\), entonces \\(\mathbb{P}\_\theta(L \le \theta \le U) = \mathbb{P}(a \le Q \le b) = 1 - \alpha\\) para todo \\(\theta\\). Cuando \\(q\\) es monótona en \\(\theta\\), «despejar» \\(\theta\\) en las desigualdades da el intervalo directamente.

**Ejemplo 4.3 (Exponencial).** Con el pivote \\(2\lambda\sum X\_i \sim \chi^2\_{2n}\\) y la convención de valores críticos de cola superior,

\\[
1 - \alpha = \mathbb{P}\Big(\chi^2\_{1-\alpha/2,\\,2n} \le 2\lambda\sum X\_i \le \chi^2\_{\alpha/2,\\,2n}\Big) = \mathbb{P}\left(\frac{\chi^2\_{1-\alpha/2,\\,2n}}{2\sum X\_i} \le \lambda \le \frac{\chi^2\_{\alpha/2,\\,2n}}{2\sum X\_i}\right).
\\]

Con \\(n = 10\\) tiempos de vida que suman 47.3 horas y \\(\alpha = 0.05\\), se tiene \\(\chi^2\_{0.975, 20} = 9.591\\) y \\(\chi^2\_{0.025, 20} = 34.170\\), y el intervalo para la tasa de falla es \\([0.101,\ 0.361]\\) fallas por hora. El intervalo para la vida media \\(1/\lambda\\) se obtiene invirtiendo los extremos: \\([2.77,\ 9.86]\\) horas.

**Ejemplo 4.4 (Uniforme).** Con el pivote \\(X\_{(n)}/\theta\\), cuya función de distribución es \\(u^n\\) en \\((0,1)\\), se tiene \\(\mathbb{P}(\alpha^{1/n} \le X\_{(n)}/\theta \le 1) = 1 - \alpha\\), y el intervalo es

\\[
\Big[X\_{(n)},\ \frac{X\_{(n)}}{\alpha^{1/n}}\Big].
\\]

Es unilateral en el sentido de que el extremo inferior es el propio máximo, que es una cota segura. La elección \\(a = \alpha^{1/n}\\), \\(b = 1\\) da el intervalo más corto entre los de la forma \\([X\_{(n)}/b,\ X\_{(n)}/a]\\) (ejercicio 3).

### Elección de los extremos

Las constantes \\(a\\) y \\(b\\) no son únicas. La elección usual, de **colas iguales**, toma \\(\mathbb{P}(Q < a) = \mathbb{P}(Q > b) = \alpha/2\\). Cuando la densidad del pivote es simétrica y unimodal y el intervalo resulta de la forma \\([\hat{\theta} - c\_1 W, \hat{\theta} + c\_2 W]\\), la elección de colas iguales produce además el intervalo más corto. Para pivotes asimétricos, como la ji cuadrada, el intervalo de colas iguales no es el más corto, pero se usa por sencillez y porque reparte el riesgo de error simétricamente.

**Intervalos unilaterales.** Si solo interesa una cota (una resistencia mínima garantizada, una tasa de defectos máxima), se toma \\(\mathbb{P}(Q \le b) = 1-\alpha\\) con \\(a\\) en el extremo del soporte. Por ejemplo, \\(\overline{X} - t\_{\alpha, n-1}\\,S/\sqrt{n}\\) es una **cota inferior de confianza** \\(1-\alpha\\) para la media normal.
