# 5.3 Pruebas para una y dos poblaciones

Las pruebas de esta sección usan los mismos pivotes que los intervalos de la Unidad 4: se evalúa el pivote en el valor del parámetro que fija \\(H\_0\\) y se compara con su distribución. En todas, la alternativa puede ser unilateral o bilateral, y la región crítica se coloca en la cola (o las colas) que corresponde a la alternativa.

---

## 5.3.1 Pruebas para medias: muestras independientes y pareadas

**Una muestra.** Para \\(H\_0 : \mu = \mu\_0\\) con una muestra de \\(\mathcal{N}(\mu, \sigma^2)\\):

| | Estadístico | Distribución bajo \\(H\_0\\) |
|---|---|---|
| \\(\sigma\\) conocida | \\(Z = \dfrac{\overline{X} - \mu\_0}{\sigma/\sqrt{n}}\\) | \\(\mathcal{N}(0,1)\\) |
| \\(\sigma\\) desconocida | \\(T = \dfrac{\overline{X} - \mu\_0}{S/\sqrt{n}}\\) | \\(t\_{n-1}\\) |

| Alternativa | Región crítica (\\(T\\)) | Valor p |
|---|---|---|
| \\(\mu > \mu\_0\\) | \\(T > t\_{\alpha,n-1}\\) | \\(\mathbb{P}(t\_{n-1} \ge t\_{\text{obs}})\\) |
| \\(\mu < \mu\_0\\) | \\(T < -t\_{\alpha,n-1}\\) | \\(\mathbb{P}(t\_{n-1} \le t\_{\text{obs}})\\) |
| \\(\mu \ne \mu\_0\\) | \\(\lvert T\rvert > t\_{\alpha/2,n-1}\\) | \\(2\\,\mathbb{P}(t\_{n-1} \ge \lvert t\_{\text{obs}}\rvert)\\) |

Por el ejemplo 5.13, la prueba \\(t\\) bilateral es la prueba de razón de verosimilitudes. Sus propiedades de robustez son las del intervalo \\(t\\) (sección 4.2.1).

**Ejemplo 5.16.** La norma exige que la resistencia media de las probetas sea al menos de 30 MPa. Con los datos del ejemplo 4.6 se prueba \\(H\_0 : \mu \le 30\\) contra \\(H\_1 : \mu > 30\\). Se tiene

\\[
t\_{\text{obs}} = \frac{31.025 - 30}{1.4320/\sqrt{8}} = 2.025, \qquad p = \mathbb{P}(t\_7 \ge 2.025) = 0.041 .
\\]

Al nivel 0.05 se rechaza \\(H\_0\\): los datos respaldan que la mezcla cumple la norma. Al nivel 0.01, no. Obsérvese la formulación: la afirmación que se quiere respaldar con evidencia va en la alternativa.

**Dos muestras independientes.** Para \\(H\_0 : \mu\_1 - \mu\_2 = \delta\_0\\) (usualmente \\(\delta\_0 = 0\\)) se usan los estadísticos de la sección 4.3.1 evaluados en \\(\delta\_0\\):

- varianzas iguales: \\(T = \dfrac{\overline{X} - \overline{Y} - \delta\_0}{S\_p\sqrt{1/n\_1 + 1/n\_2}} \sim t\_{n\_1+n\_2-2}\\);
- prueba de Welch: \\(T\_W = \dfrac{\overline{X} - \overline{Y} - \delta\_0}{\sqrt{S\_1^2/n\_1 + S\_2^2/n\_2}} \overset{\cdot}{\sim} t\_\nu\\), con \\(\nu\\) de Welch-Satterthwaite.

Como en los intervalos, la prueba de Welch es la recomendada por omisión.

**Muestras pareadas.** Con las diferencias \\(D\_i = X\_i - Y\_i\\), la prueba es la prueba \\(t\\) de una muestra para \\(H\_0 : \mu\_D = \delta\_0\\): \\(T = (\overline{D} - \delta\_0)/(S\_D/\sqrt{n}) \sim t\_{n-1}\\).

**Ejemplo 5.17.** Para los tiempos de reacción del ejemplo 4.10, con \\(H\_0 : \mu\_D = 0\\) contra \\(H\_1 : \mu\_D > 0\\) (la falta de sueño aumenta el tiempo de reacción), \\(t\_{\text{obs}} = 16.83/(6.01/\sqrt{6}) = 6.86\\), y \\(p = \mathbb{P}(t\_5 \ge 6.86) \approx 0.0005\\).

---

## 5.3.2 Pruebas para varianzas: ji cuadrada y F

**Una varianza.** Para \\(H\_0 : \sigma^2 = \sigma\_0^2\\) con una muestra normal, el estadístico es

\\[
\chi^2 = \frac{(n-1)S^2}{\sigma\_0^2} \sim \chi^2\_{n-1} \quad \text{bajo } H\_0 .
\\]

Contra \\(\sigma^2 > \sigma\_0^2\\) se rechaza si \\(\chi^2 > \chi^2\_{\alpha,n-1}\\); contra \\(\sigma^2 < \sigma\_0^2\\), si \\(\chi^2 < \chi^2\_{1-\alpha,n-1}\\); contra \\(\sigma^2 \ne \sigma\_0^2\\), si cae fuera de \\([\chi^2\_{1-\alpha/2,n-1},\ \chi^2\_{\alpha/2,n-1}]\\).

**Cociente de varianzas.** Para \\(H\_0 : \sigma\_1^2 = \sigma\_2^2\\) con dos muestras normales independientes,

\\[
F = \frac{S\_1^2}{S\_2^2} \sim F\_{n\_1-1,\\,n\_2-1} \quad \text{bajo } H\_0 .
\\]

Contra \\(\sigma\_1^2 > \sigma\_2^2\\) se rechaza si \\(F > F\_{\alpha, n\_1-1, n\_2-1}\\); para la alternativa bilateral, si \\(F > F\_{\alpha/2, n\_1-1, n\_2-1}\\) o \\(F < F\_{1-\alpha/2, n\_1-1, n\_2-1}\\).

Ambas pruebas son de razón de verosimilitudes (ejercicio 9) y comparten la falta de robustez de los intervalos correspondientes. Para comparar variabilidades sin suponer normalidad se usan pruebas como la de Levene, que aplica un análisis de varianza a las desviaciones absolutas respecto a la media o la mediana de cada grupo (`stats.levene`).

---

## 5.3.3 Pruebas para proporciones

**Una proporción.** Para \\(H\_0 : p = p\_0\\) con \\(n\\) ensayos de Bernoulli, el estadístico es

\\[
Z = \frac{\hat{p} - p\_0}{\sqrt{p\_0(1 - p\_0)/n}} \overset{\cdot}{\sim} \mathcal{N}(0,1) \quad \text{bajo } H\_0 .
\\]

A diferencia del intervalo de Wald, el error estándar se calcula con \\(p\_0\\), que es conocido bajo \\(H\_0\\). Esta es la **prueba de puntaje** (score), y su inversión da el intervalo de Wilson (sección 5.4). Con \\(n\\) pequeño se usa la **prueba binomial exacta**, que calcula el valor p directamente con la distribución \\(\mathrm{Bin}(n, p\_0)\\) (`stats.binomtest`).

**Dos proporciones.** Para \\(H\_0 : p\_1 = p\_2\\) con muestras independientes, bajo \\(H\_0\\) ambas proporciones estiman el mismo valor \\(p\\), que se estima combinando las muestras: \\(\hat{p} = (y\_1 + y\_2)/(n\_1 + n\_2)\\). El estadístico es

\\[
Z = \frac{\hat{p}\_1 - \hat{p}\_2}{\sqrt{\hat{p}(1 - \hat{p})\\,(1/n\_1 + 1/n\_2)}} \overset{\cdot}{\sim} \mathcal{N}(0,1) \quad \text{bajo } H\_0 .
\\]

La prueba bilateral es equivalente a la prueba ji cuadrada de homogeneidad en una tabla \\(2 \times 2\\) (sección 6.1): \\(Z^2\\) es el estadístico ji cuadrada de Pearson.

**Ejemplo 5.18.** Con los cálculos pequeños del ejemplo 1.8 (\\(y\_1 = 81\\) de \\(n\_1 = 87\\); \\(y\_2 = 234\\) de \\(n\_2 = 270\\)), \\(\hat{p} = 315/357 = 0.882\\) y

\\[
z\_{\text{obs}} = \frac{0.931 - 0.867}{\sqrt{0.882(0.118)(1/87 + 1/270)}} = 1.62, \qquad p = 2(1 - \Phi(1.62)) \approx 0.105 .
\\]

Al nivel 0.05 no se rechaza la igualdad de proporciones, en concordancia con el intervalo del ejemplo 4.12, que incluía al cero.
