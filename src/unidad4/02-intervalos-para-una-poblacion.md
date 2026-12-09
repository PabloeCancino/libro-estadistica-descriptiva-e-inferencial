# 4.2 Intervalos para una población

En esta sección y la siguiente se aplica el método del pivote a los modelos de uso más frecuente. Se escribe siempre el intervalo bilateral de colas iguales, de nivel \\(1 - \alpha\\), con la convención de valores críticos de cola superior: \\(z\_{\alpha/2}\\), \\(t\_{\alpha/2,\nu}\\), \\(\chi^2\_{\alpha/2,\nu}\\) y \\(F\_{\alpha/2,\nu\_1,\nu\_2}\\).

---

## 4.2.1 Media con varianza conocida y desconocida

**Proposición 4.5.** Sea \\(X\_1, \dots, X\_n\\) una muestra de \\(\mathcal{N}(\mu, \sigma^2)\\).

1. Si \\(\sigma\\) es conocida, \\(\displaystyle \overline{X} \pm z\_{\alpha/2}\\,\frac{\sigma}{\sqrt{n}}\\) es un intervalo de confianza de nivel \\(1-\alpha\\) para \\(\mu\\).
2. Si \\(\sigma\\) es desconocida, \\(\displaystyle \overline{X} \pm t\_{\alpha/2,\\,n-1}\\,\frac{S}{\sqrt{n}}\\) es un intervalo de confianza de nivel \\(1-\alpha\\) para \\(\mu\\).

*Demostración.* (2) Por el corolario 2.16, \\(T = (\overline{X} - \mu)/(S/\sqrt{n}) \sim t\_{n-1}\\), y por simetría de la \\(t\\),

\\[
1 - \alpha = \mathbb{P}\big(-t\_{\alpha/2,n-1} \le T \le t\_{\alpha/2,n-1}\big) = \mathbb{P}\Big(\overline{X} - t\_{\alpha/2,n-1}\tfrac{S}{\sqrt{n}} \le \mu \le \overline{X} + t\_{\alpha/2,n-1}\tfrac{S}{\sqrt{n}}\Big).
\\]

(1) es igual con el pivote normal. \\(\blacksquare\\)

La cantidad \\(t\_{\alpha/2,n-1}S/\sqrt{n}\\) es el **margen de error**. Como \\(t\_{\alpha/2,n-1} > z\_{\alpha/2}\\), el intervalo \\(t\\) es más ancho que el \\(z\\): es el precio de estimar \\(\sigma\\). Para \\(\alpha = 0.05\\), \\(t\_{0.025,4} = 2.776\\), \\(t\_{0.025,9} = 2.262\\), \\(t\_{0.025,29} = 2.045\\) y \\(z\_{0.025} = 1.960\\); con \\(n \ge 30\\) la diferencia es pequeña.

**Ejemplo 4.6.** Las resistencias a la compresión (en MPa) de \\(n = 8\\) probetas de concreto de una misma mezcla son 31.2, 29.8, 33.5, 30.6, 32.1, 28.9, 31.7 y 30.4 (datos ilustrativos). Se calcula \\(\bar{x} = 31.025\\) y \\(s = 1.4320\\). Con \\(t\_{0.025,7} = 2.365\\), el intervalo de 95 % para la resistencia media es

\\[
31.025 \pm 2.365\cdot\frac{1.4320}{\sqrt{8}} = 31.025 \pm 1.197 = [29.83,\ 32.22]\ \text{MPa}.
\\]

**Robustez.** El intervalo \\(t\\) supone normalidad. Por el teorema 2.26, sin embargo, el pivote es asintóticamente \\(\mathcal{N}(0,1)\\) para cualquier población con varianza finita, de modo que para \\(n\\) grande el nivel real es aproximadamente \\(1-\alpha\\). La aproximación es buena con \\(n\\) moderado si la población es aproximadamente simétrica, y mala con muestras pequeñas de poblaciones muy asimétricas o con valores atípicos. Antes de usar el intervalo conviene examinar los datos con las herramientas de la Unidad 1 y, si hace falta, con un gráfico cuantil-cuantil (sección 6.3).

---

## 4.2.2 Varianza de una población normal

**Proposición 4.7.** Si \\(X\_1, \dots, X\_n\\) es una muestra de \\(\mathcal{N}(\mu, \sigma^2)\\), un intervalo de confianza de nivel \\(1-\alpha\\) para \\(\sigma^2\\) es

\\[
\left[\frac{(n-1)S^2}{\chi^2\_{\alpha/2,\\,n-1}},\ \frac{(n-1)S^2}{\chi^2\_{1-\alpha/2,\\,n-1}}\right].
\\]

Tomando raíces cuadradas se obtiene un intervalo para \\(\sigma\\).

*Demostración.* Con el pivote \\((n-1)S^2/\sigma^2 \sim \chi^2\_{n-1}\\) (teorema 2.14),

\\[
1 - \alpha = \mathbb{P}\Big(\chi^2\_{1-\alpha/2,n-1} \le \frac{(n-1)S^2}{\sigma^2} \le \chi^2\_{\alpha/2,n-1}\Big),
\\]

y al despejar \\(\sigma^2\\) se invierten las desigualdades. \\(\blacksquare\\)

**Ejemplo 4.8.** Para las probetas del ejemplo 4.6, \\((n-1)s^2 = 7(1.4320)^2 = 14.355\\), \\(\chi^2\_{0.025,7} = 16.013\\) y \\(\chi^2\_{0.975,7} = 1.690\\). El intervalo de 95 % para \\(\sigma^2\\) es \\([0.896,\ 8.495]\\), y para \\(\sigma\\), \\([0.95,\ 2.91]\\) MPa. El intervalo es muy ancho y asimétrico respecto a \\(s = 1.43\\): estimar una varianza con precisión requiere muestras mucho mayores que estimar una media.

> **Advertencia.** A diferencia del intervalo \\(t\\), este intervalo **no** es robusto: su nivel real no tiende a \\(1-\alpha\\) cuando la población no es normal, ni siquiera con \\(n\\) grande, porque \\(\mathrm{Var}(S^2)\\) depende de la curtosis (sección 2.2.3). El laboratorio de la Unidad 2 (práctica 2.3) mostró el efecto.

---

## 4.2.3 Proporción

Sea \\(X\_1, \dots, X\_n\\) una muestra de \\(\mathrm{Bernoulli}(p)\\) y \\(\hat{p} = \overline{X}\\). No existe un pivote exacto con distribución continua, y se usan pivotes asintóticos.

**El intervalo de Wald.** Por el teorema central del límite y el teorema 2.26 (con \\(\hat{p}(1-\hat{p})\\) en el papel de \\(S^2\\)),

\\[
\frac{\hat{p} - p}{\sqrt{\hat{p}(1-\hat{p})/n}} \xrightarrow{d} \mathcal{N}(0,1),
\\]

lo que da el intervalo de nivel aproximado \\(1-\alpha\\)

\\[
\hat{p} \pm z\_{\alpha/2}\sqrt{\frac{\hat{p}(1-\hat{p})}{n}} .
\\]

Es el intervalo de los textos elementales y de los informes de encuestas, pero su cobertura real puede quedar muy por debajo del nivel nominal cuando \\(p\\) está cerca de 0 o de 1, aun con \\(n\\) de varios cientos, y oscila de manera errática con \\(n\\) (Brown, Cai y DasGupta, 2001). Si \\(\hat{p} = 0\\), el intervalo degenera en el punto \\(\\{0\\}\\).

**El intervalo de Wilson.** Se obtiene sin sustituir \\(p\\) por \\(\hat{p}\\) en la varianza: se buscan los valores de \\(p\\) que satisfacen

\\[
\frac{|\hat{p} - p|}{\sqrt{p(1-p)/n}} \le z, \qquad z = z\_{\alpha/2}.
\\]

Elevando al cuadrado, \\((\hat{p} - p)^2 \le z^2 p(1-p)/n\\), que es una desigualdad cuadrática en \\(p\\). Sus raíces dan el intervalo

\\[
\frac{\hat{p} + \dfrac{z^2}{2n}}{1 + \dfrac{z^2}{n}} \ \pm\ \frac{z}{1 + \dfrac{z^2}{n}}\sqrt{\frac{\hat{p}(1-\hat{p})}{n} + \frac{z^2}{4n^2}} .
\\]

Su centro está desplazado de \\(\hat{p}\\) hacia \\(1/2\\), nunca sale de \\([0,1]\\) y su cobertura es cercana a la nominal incluso con \\(n\\) pequeño. Es el intervalo recomendado para una proporción. Para \\(\alpha = 0.05\\), una aproximación cómoda es el intervalo de **Agresti-Coull**: el de Wald calculado con \\(\tilde{p} = (y + 2)/(n + 4)\\) y \\(n + 4\\) en lugar de \\(\hat{p}\\) y \\(n\\), donde \\(y\\) es el número de éxitos.

**Ejemplo 4.9.** En una muestra de \\(n = 50\\) egresados, \\(y = 4\\) trabajan fuera del estado. Con \\(\hat{p} = 0.08\\):

- Wald: \\(0.08 \pm 1.96\sqrt{0.08 \cdot 0.92/50} = [0.005,\ 0.155]\\);
- Wilson: \\([0.032,\ 0.188]\\).

El de Wilson está corrido hacia la derecha, porque la distribución de \\(\hat{p}\\) es asimétrica cuando \\(p\\) es pequeño.

Existe también un intervalo **exacto** (de Clopper y Pearson) que invierte las probabilidades binomiales y garantiza cobertura de al menos \\(1-\alpha\\); es conservador, es decir, suele ser más ancho de lo necesario. Se obtiene con `stats.binomtest(y, n).proportion_ci(method="exact")`.
