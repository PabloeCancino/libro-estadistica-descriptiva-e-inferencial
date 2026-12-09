# 6.2 Pruebas no paramétricas

Las pruebas \\(t\\) y \\(F\\) suponen normalidad. Las pruebas de esta sección solo suponen que la distribución es continua (y, en algún caso, simétrica), y su distribución bajo \\(H\_0\\) es la misma para todas las poblaciones que cumplen ese supuesto. Por eso se llaman **no paramétricas** o **de distribución libre**. Se basan en los signos y los rangos de los datos, no en sus valores, y heredan la resistencia de la mediana frente a valores atípicos.

---

## 6.2.1 Prueba de los signos y prueba binomial

Sea \\(X\_1, \dots, X\_n\\) una muestra de una distribución continua con mediana \\(m\\). Para \\(H\_0 : m = m\_0\\), el estadístico de los signos es

\\[
S = \\#\\{i : X\_i > m\_0\\} .
\\]

**Proposición 6.4.** Bajo \\(H\_0\\), \\(S \sim \mathrm{Bin}(n, 1/2)\\), cualquiera que sea la distribución continua de los datos.

*Demostración.* Cada indicadora \\(\mathbf{1}\\{X\_i > m\_0\\}\\) es Bernoulli con probabilidad \\(\mathbb{P}(X\_i > m\_0) = 1 - F(m\_0) = 1/2\\), porque \\(m\_0\\) es la mediana y \\(F\\) es continua; las indicadoras son independientes. \\(\blacksquare\\)

La prueba de los signos es, por tanto, la **prueba binomial exacta** de \\(H\_0 : p = 1/2\\) aplicada a \\(S\\). Contra \\(H\_1 : m > m\_0\\) se rechaza cuando \\(S\\) es grande; el valor p es \\(\mathbb{P}(\mathrm{Bin}(n, 1/2) \ge s\_{\text{obs}})\\). Para \\(n\\) grande, \\((S - n/2)/\sqrt{n/4} \overset{\cdot}{\sim} \mathcal{N}(0,1)\\). Si algún dato es exactamente igual a \\(m\_0\\), lo cual puede ocurrir por redondeo, se descarta y se reduce \\(n\\).

Con datos pareados se aplica a las diferencias \\(D\_i\\) para \\(H\_0 : m\_D = 0\\): se cuentan los pares en que el tratamiento mejora el resultado.

**Ejemplo 6.5.** Con un nuevo método de estudio, 9 de 12 estudiantes mejoraron su calificación y 3 la empeoraron. Para \\(H\_0 : m\_D = 0\\) contra \\(H\_1 : m\_D > 0\\),

\\[
p = \mathbb{P}(\mathrm{Bin}(12, 1/2) \ge 9) = \frac{\binom{12}{9} + \binom{12}{10} + \binom{12}{11} + \binom{12}{12}}{2^{12}} = \frac{299}{4096} = 0.073 .
\\]

La prueba de los signos es muy general, pero desperdicia información: solo usa el sentido de cada diferencia, no su magnitud.

---

## 6.2.2 Prueba de rangos con signo de Wilcoxon

Si además se supone que la distribución es **simétrica** respecto a su mediana, se puede aprovechar la magnitud de las desviaciones a través de sus rangos.

**Definición 6.6.** Sean \\(D\_i = X\_i - m\_0\\), \\(i = 1, \dots, n\\). Se ordenan los valores absolutos \\(|D\_1|, \dots, |D\_n|\\) y se asigna a cada uno su rango \\(R\_i\\) (1 al menor). El **estadístico de rangos con signo de Wilcoxon** es la suma de los rangos de las diferencias positivas:

\\[
W^+ = \sum\_{i=1}^n R\_i\\,\mathbf{1}\\{D\_i > 0\\} .
\\]

**Teorema 6.7.** Si los \\(D\_i\\) son iid con distribución continua y simétrica respecto al cero, entonces

\\[
W^+ \overset{d}{=} \sum\_{k=1}^n k\\,B\_k, \qquad B\_1, \dots, B\_n \overset{\text{iid}}{\sim} \mathrm{Bernoulli}(1/2),
\\]

y en consecuencia

\\[
\mathbb{E}[W^+] = \frac{n(n+1)}{4}, \qquad \mathrm{Var}(W^+) = \frac{n(n+1)(2n+1)}{24} .
\\]

*Demostración.* Por la simetría, \\(D\_i \overset{d}{=} -D\_i\\), y se puede escribir \\(D\_i = \varepsilon\_i|D\_i|\\), donde el signo \\(\varepsilon\_i = \pm 1\\) es independiente de \\(|D\_i|\\) y toma cada valor con probabilidad \\(1/2\\) (ejercicio 8). Los rangos dependen solo de los valores absolutos, y por tanto son independientes de los signos. Sea \\(B\_k\\) la indicadora de que la diferencia con rango \\(k\\) es positiva. Condicionalmente a los valores absolutos, los \\(B\_k\\) son iid Bernoulli(1/2), y \\(W^+ = \sum\_k k B\_k\\). Como esta distribución condicional no depende de los valores absolutos, también es la incondicional. Finalmente,

\\[
\mathbb{E}[W^+] = \frac{1}{2}\sum\_{k=1}^n k = \frac{n(n+1)}{4}, \qquad \mathrm{Var}(W^+) = \frac{1}{4}\sum\_{k=1}^n k^2 = \frac{n(n+1)(2n+1)}{24}. \quad \blacksquare
\\]

La distribución exacta de \\(W^+\\) se obtiene contando: cada uno de los \\(2^n\\) vectores de signos es equiprobable, y \\(\mathbb{P}(W^+ = w)\\) es el número de subconjuntos de \\(\\{1, \dots, n\\}\\) cuya suma es \\(w\\), dividido entre \\(2^n\\). Para \\(n\\) moderado se usa la aproximación normal con los momentos del teorema.

**Ejemplo 6.8.** Para los tiempos de reacción del ejemplo 4.10, las seis diferencias son positivas, de modo que \\(W^+ = 1 + 2 + \dots + 6 = 21\\), el valor máximo posible. El valor p unilateral exacto es \\(\mathbb{P}(W^+ = 21) = 1/2^6 = 0.0156\\). Con solo seis pares, ninguna prueba de rangos puede dar un valor p menor.

Con datos pareados, la prueba de Wilcoxon es la alternativa no paramétrica a la prueba \\(t\\) pareada. Si hay empates entre los \\(|D\_i|\\), se asignan rangos promedio y se corrige la varianza; `stats.wilcoxon` lo hace automáticamente.

---

## 6.2.3 Prueba de Mann-Whitney

Para comparar dos poblaciones con muestras independientes \\(X\_1, \dots, X\_{n\_1}\\) y \\(Y\_1, \dots, Y\_{n\_2}\\), de distribuciones continuas \\(F\\) y \\(G\\), la hipótesis nula es \\(H\_0 : F = G\\).

**Definición 6.9.** El **estadístico de Mann-Whitney** es el número de pares en los que la observación de la primera muestra supera a la de la segunda:

\\[
U = \sum\_{i=1}^{n\_1}\sum\_{j=1}^{n\_2}\mathbf{1}\\{X\_i > Y\_j\\} .
\\]

Una forma equivalente, debida a Wilcoxon, ordena juntas las \\(n\_1 + n\_2\\) observaciones y suma los rangos de la primera muestra, \\(W = \sum\_i \mathrm{rango}(X\_i)\\). Se cumple \\(W = U + n\_1(n\_1 + 1)/2\\) (ejercicio 10), de modo que ambas pruebas son la misma.

**Proposición 6.10.** Bajo \\(H\_0\\):

1. todas las \\(\binom{n\_1 + n\_2}{n\_1}\\) asignaciones de rangos a la primera muestra son equiprobables, y la distribución de \\(U\\) no depende de \\(F\\);
2. \\(\mathbb{E}[U] = \dfrac{n\_1 n\_2}{2}\\) y \\(\mathrm{Var}(U) = \dfrac{n\_1 n\_2 (n\_1 + n\_2 + 1)}{12}\\).

*Demostración.* (1) Bajo \\(H\_0\\), las \\(n\_1 + n\_2\\) observaciones son iid con distribución continua, de modo que todas sus ordenaciones son equiprobables; los rangos de la primera muestra forman un subconjunto aleatorio uniforme de tamaño \\(n\_1\\). (2) Para la media, \\(\mathbb{P}(X\_i > Y\_j) = 1/2\\) por simetría, y hay \\(n\_1 n\_2\\) pares. La varianza se obtiene calculando las covarianzas entre las indicadoras que comparten un índice (ejercicio 11). \\(\blacksquare\\)

**Interpretación.** \\(U/(n\_1 n\_2)\\) estima \\(\mathbb{P}(X > Y)\\), la probabilidad de que una observación de la primera población supere a una de la segunda. La prueba es sensible a alternativas en las que esta probabilidad difiere de \\(1/2\\); en particular, a desplazamientos de localización \\(G(x) = F(x - \Delta)\\). Es frecuente leer que «compara medianas», pero eso solo es cierto bajo el modelo de desplazamiento.

**Ejemplo 6.11.** Tiempos de secado (en horas) de dos pinturas (datos ilustrativos):

- Pintura A: 12.1, 14.3, 11.8, 15.2, 13.9, 16.4, 12.7
- Pintura B: 10.2, 11.5, 12.0, 9.8, 11.1, 13.0

Contando los pares, \\(U = 38\\) de \\(42\\) posibles, de modo que la estimación de \\(\mathbb{P}(X > Y)\\) es \\(0.90\\). El valor p bilateral exacto es \\(0.014\\); la prueba de Welch da \\(0.010\\).

### Eficiencia de las pruebas de rangos

¿Cuánto se pierde al usar rangos en lugar de los valores? La **eficiencia relativa asintótica** de la prueba de Wilcoxon (o Mann-Whitney) frente a la prueba \\(t\\), definida como el cociente de los tamaños de muestra que necesitan para la misma potencia contra alternativas cercanas, es:

- \\(3/\pi \approx 0.955\\) si la población es normal: la pérdida es de apenas 5 %;
- nunca menor que \\(108/125 = 0.864\\), para ninguna distribución continua (Hodges y Lehmann, 1956);
- mayor que 1, y sin cota superior, para distribuciones con colas pesadas.

Para la prueba de los signos frente a la \\(t\\) en poblaciones normales la eficiencia es \\(2/\pi \approx 0.64\\), la misma que la de la mediana frente a la media (sección 3.3.3). Estas cifras explican la recomendación usual: las pruebas de rangos son una opción segura cuando se duda de la normalidad, y cuestan muy poco cuando la normalidad sí se cumple.
