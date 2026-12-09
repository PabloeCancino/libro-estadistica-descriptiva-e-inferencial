# 1.4 Nociones de diseño de estudios

Las secciones anteriores describen los datos que se tienen. La inferencia pretende ir más allá: decir algo sobre la población de la que provienen, o sobre el efecto de una intervención. Que esto sea posible depende de cómo se obtuvieron los datos, y ninguna técnica de análisis corrige un mal diseño.

---

## 1.4.1 Población, muestra y muestreo aleatorio

**Definición 1.31.** Una **muestra** es un subconjunto de la población cuyas unidades se observan. Un **parámetro** es una característica numérica de la población (por ejemplo, la proporción \\(p\\) de estudiantes que usan camión); un **estadístico** es una característica numérica calculada con la muestra (la proporción muestral \\(\hat{p}\\)).

El parámetro es fijo y, en general, desconocido. El estadístico se conoce una vez tomada la muestra, pero cambia de una muestra a otra. Toda la inferencia descansa en entender cómo varía el estadístico, y para eso la muestra tiene que obtenerse mediante un mecanismo aleatorio conocido.

**Definición 1.32 (Muestreo aleatorio simple).** Sea una población finita de \\(N\\) unidades. Una **muestra aleatoria simple (m.a.s.) sin reemplazo** de tamaño \\(n\\) es un subconjunto elegido de modo que cada uno de los \\(\binom{N}{n}\\) subconjuntos de tamaño \\(n\\) tiene la misma probabilidad \\(1/\binom{N}{n}\\) de ser elegido.

**Proposición 1.33.** En una m.a.s. sin reemplazo de tamaño \\(n\\), cada unidad de la población pertenece a la muestra con probabilidad \\(n/N\\), y cada par de unidades distintas pertenece a ella con probabilidad \\(\dfrac{n(n-1)}{N(N-1)}\\).

*Demostración.* Los subconjuntos de tamaño \\(n\\) que contienen a una unidad fija se forman eligiendo las otras \\(n-1\\) entre las \\(N-1\\) restantes. La probabilidad es

\\[
\frac{\binom{N-1}{n-1}}{\binom{N}{n}} = \frac{(N-1)!\\; n!\\,(N-n)!}{(n-1)!\\,(N-n)!\\; N!} = \frac{n}{N}.
\\]

Para un par fijo se eligen las otras \\(n-2\\) entre \\(N-2\\), y el mismo cálculo da \\(\binom{N-2}{n-2}/\binom{N}{n} = n(n-1)/(N(N-1))\\). \\(\blacksquare\\)

La probabilidad de inclusión \\(n/N\\) es la misma para todas las unidades: la m.a.s. no favorece a ningún subgrupo. Las probabilidades de inclusión conjunta se usan en la Unidad 2 de *Teoría del Muestreo* para calcular la varianza de los estimadores; allí se estudian también los diseños estratificado, por conglomerados y sistemático.

Si el muestreo se hace **con reemplazo**, las \\(n\\) extracciones son independientes y cada una tiene la distribución de la población. Cuando \\(N\\) es muy grande frente a \\(n\\), la diferencia entre muestrear con o sin reemplazo es despreciable: la probabilidad de que una m.a.s. con reemplazo repita alguna unidad es a lo más \\(\binom{n}{2}/N\\). Esto motiva el modelo que se usa en el resto del libro.

> **Modelo de muestra aleatoria.** Los datos \\(x\_1, \dots, x\_n\\) se consideran valores observados de variables aleatorias \\(X\_1, \dots, X\_n\\) **independientes e idénticamente distribuidas** con la distribución \\(F\\) de la población. La Unidad 2 parte de esta definición.

### Fuentes de sesgo

Una muestra que no se obtiene al azar puede representar sistemáticamente mal a la población. Los mecanismos más comunes son:

- **sesgo de selección**: el marco muestral o el procedimiento excluye a una parte de la población (una encuesta telefónica excluye a quien no tiene teléfono);
- **respuesta voluntaria**: responden quienes tienen una opinión fuerte, casi siempre negativa;
- **no respuesta**: las unidades elegidas que no responden pueden diferir de las que sí lo hacen;
- **sesgo de respuesta**: la redacción de la pregunta o la presencia del entrevistador influyen en la respuesta.

Aumentar el tamaño de muestra reduce la variabilidad de un estadístico, pero no corrige el sesgo. Una muestra grande y sesgada da una respuesta precisa a una pregunta equivocada.

---

## 1.4.2 Estudios observacionales y experimentales

**Definición 1.34.** En un **estudio observacional** se registran las variables sin intervenir sobre las unidades. En un **experimento** el investigador asigna deliberadamente un **tratamiento** a las unidades y observa la **respuesta**.

El ejemplo 1.8 es observacional: los médicos eligieron el tratamiento según el caso, y el tamaño del cálculo quedó asociado con el tratamiento. Cualquier diferencia en la respuesta puede deberse al tratamiento o a esa variable de confusión, y los datos no permiten separarlas. Un experimento evita el problema asignando el tratamiento al azar.

**Principios del diseño experimental.**

1. **Control:** comparar al menos dos condiciones, una de ellas de referencia (placebo o tratamiento estándar), en circunstancias por lo demás iguales.
2. **Aleatorización:** asignar los tratamientos a las unidades mediante un mecanismo aleatorio.
3. **Replicación:** aplicar cada tratamiento a varias unidades, para poder distinguir el efecto del tratamiento de la variación natural.
4. **Bloqueo:** cuando se conoce una variable que influye en la respuesta, formar grupos homogéneos respecto a ella y aleatorizar dentro de cada grupo.

La aleatorización es el principio que justifica la inferencia causal, y su efecto puede demostrarse.

**Proposición 1.35 (La aleatorización equilibra las covariables en promedio).** Sean \\(c\_1, \dots, c\_N\\) los valores de una covariable cualquiera (medida o no) en \\(N\\) unidades experimentales. Se asigna el tratamiento a una m.a.s. sin reemplazo de \\(n\\) unidades, con \\(0 < n < N\\), y el control a las \\(N - n\\) restantes. Sean \\(\bar{c}\_T\\) y \\(\bar{c}\_C\\) los promedios de la covariable en cada grupo. Entonces \\(\mathbb{E}[\bar{c}\_T - \bar{c}\_C] = 0\\).

*Demostración.* Sea \\(I\_u\\) la indicadora de que la unidad \\(u\\) recibe el tratamiento. Por la proposición 1.33, \\(\mathbb{E}[I\_u] = n/N\\). Entonces

\\[
\mathbb{E}[\bar{c}\_T] = \frac{1}{n}\sum\_{u=1}^N c\_u\\, \mathbb{E}[I\_u] = \frac{1}{N}\sum\_{u=1}^N c\_u = \bar{c},
\\]

y del mismo modo \\(\mathbb{E}[\bar{c}\_C] = \frac{1}{N-n}\sum\_u c\_u\\,(1 - n/N) = \bar{c}\\). \\(\blacksquare\\)

El resultado vale para todas las covariables a la vez, incluidas las que el investigador no conoce. Ninguna asignación particular queda perfectamente equilibrada, pero el desequilibrio es aleatorio, no sistemático, y la teoría de probabilidad permite medirlo. Por eso, en un experimento aleatorizado, una diferencia en la respuesta demasiado grande para atribuirla al azar de la asignación es evidencia de un efecto del tratamiento. Cuantificar «demasiado grande» es el objeto de las Unidades 5 y 7. El estudio sistemático de los diseños experimentales corresponde a la UA *Diseño de Experimentos*.
