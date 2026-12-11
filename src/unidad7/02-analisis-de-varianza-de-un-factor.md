# 7.2 Análisis de varianza de un factor

La prueba \\(t\\) de la sección 5.3.1 compara las medias de dos poblaciones. Cuando hay \\(k \ge 3\\) grupos (tres métodos de enseñanza, cuatro fertilizantes, cinco proveedores), hacer todas las comparaciones por pares con pruebas \\(t\\) de nivel \\(\alpha\\) eleva la probabilidad de cometer al menos un error tipo I muy por encima de \\(\alpha\\). El **análisis de varianza** (ANOVA) contrasta de una sola vez la hipótesis de que todas las medias son iguales. Es la puerta de entrada al diseño de experimentos (UA 264).

## 7.2.1 El ANOVA como caso del modelo lineal

**Definición 7.14 (Modelo de un factor).** Se tienen \\(k\\) grupos o **tratamientos**, con \\(n\_i\\) observaciones en el grupo \\(i\\) y \\(N = n\_1 + \dots + n\_k\\) observaciones en total. El modelo es

\\[
Y\_{ij} = \mu\_i + \varepsilon\_{ij}, \qquad i = 1, \dots, k, \quad j = 1, \dots, n\_i,
\\]

con errores \\(\varepsilon\_{ij}\\) iid \\(\mathcal{N}(0, \sigma^2)\\). Equivalentemente, \\(Y\_{ij} = \mu + \tau\_i + \varepsilon\_{ij}\\), donde \\(\mu = \frac{1}{N}\sum\_i n\_i\mu\_i\\) es la media general y \\(\tau\_i = \mu\_i - \mu\\) es el **efecto** del tratamiento \\(i\\), que cumple \\(\sum\_i n\_i\tau\_i = 0\\).

Los supuestos son los mismos de la definición 7.1: independencia, normalidad y varianza común \\(\sigma^2\\) en todos los grupos. La hipótesis de interés es

\\[
H\_0 : \mu\_1 = \mu\_2 = \dots = \mu\_k \quad (\text{equivalentemente, } \tau\_1 = \dots = \tau\_k = 0),
\\]

contra la alternativa de que al menos dos medias difieren.

El modelo es un caso del modelo lineal. Con las **variables indicadoras** \\(d\_{l}(i) = \mathbf{1}\\{i = l\\}\\), se escribe \\(Y\_{ij} = \sum\_{l=1}^k \mu\_l\\, d\_l(i) + \varepsilon\_{ij}\\): la respuesta es una combinación lineal de variables explicativas conocidas (las indicadoras), con coeficientes desconocidos. La regresión lineal simple y el ANOVA son así dos casos de un mismo modelo, \\(\mathbf{Y} = X\boldsymbol{\beta} + \boldsymbol{\varepsilon}\\), que se estudia en general en la regresión múltiple.

Escribimos \\(\overline{Y}\_{i\cdot} = \frac{1}{n\_i}\sum\_j Y\_{ij}\\) para la media del grupo \\(i\\) y \\(\overline{Y}\_{\cdot\cdot} = \frac{1}{N}\sum\_{i,j} Y\_{ij}\\) para la media general.

**Proposición 7.15.** Los estimadores de mínimos cuadrados (y de máxima verosimilitud) de las medias son \\(\hat{\mu}\_i = \overline{Y}\_{i\cdot}\\). Los residuos son \\(e\_{ij} = Y\_{ij} - \overline{Y}\_{i\cdot}\\).

*Demostración.* \\(\sum\_{i,j}(Y\_{ij} - m\_i)^2 = \sum\_i \big[\sum\_j (Y\_{ij} - m\_i)^2\big]\\), y cada sumando depende solo de \\(m\_i\\); por el teorema 1.14 se minimiza en \\(m\_i = \overline{Y}\_{i\cdot}\\). La afirmación sobre la máxima verosimilitud se obtiene como en la proposición 7.3. \\(\blacksquare\\)

## 7.2.2 Tabla de análisis de varianza y prueba F

**Proposición 7.16 (Descomposición de la variabilidad).**

\\[
\underbrace{\sum\_{i=1}^k\sum\_{j=1}^{n\_i} (Y\_{ij} - \overline{Y}\_{\cdot\cdot})^2}\_{SCT}
= \underbrace{\sum\_{i=1}^k n\_i (\overline{Y}\_{i\cdot} - \overline{Y}\_{\cdot\cdot})^2}\_{SC\_{\text{trat}}}
+ \underbrace{\sum\_{i=1}^k\sum\_{j=1}^{n\_i} (Y\_{ij} - \overline{Y}\_{i\cdot})^2}\_{SCE} .
\\]

*Demostración.* Se escribe \\(Y\_{ij} - \overline{Y}\_{\cdot\cdot} = (\overline{Y}\_{i\cdot} - \overline{Y}\_{\cdot\cdot}) + (Y\_{ij} - \overline{Y}\_{i\cdot})\\) y se eleva al cuadrado. El término cruzado es \\(2\sum\_i (\overline{Y}\_{i\cdot} - \overline{Y}\_{\cdot\cdot}) \sum\_j (Y\_{ij} - \overline{Y}\_{i\cdot}) = 0\\), porque la suma interior es cero para cada \\(i\\). \\(\blacksquare\\)

\\(SC\_{\text{trat}}\\) mide la variabilidad **entre** grupos y \\(SCE\\) la variabilidad **dentro** de los grupos. Si \\(H\_0\\) es cierta, las medias de grupo deberían parecerse, y \\(SC\_{\text{trat}}\\) debería ser pequeña en comparación con \\(SCE\\).

**Teorema 7.17.** En el modelo de un factor con errores normales:

1. \\(SCE/\sigma^2 \sim \chi^2\_{N-k}\\), y \\(SCE\\) es independiente de \\((\overline{Y}\_{1\cdot}, \dots, \overline{Y}\_{k\cdot})\\), y por tanto de \\(SC\_{\text{trat}}\\);
2. bajo \\(H\_0\\), \\(SC\_{\text{trat}}/\sigma^2 \sim \chi^2\_{k-1}\\);
3. bajo \\(H\_0\\), con \\(CM\_{\text{trat}} = SC\_{\text{trat}}/(k-1)\\) y \\(CME = SCE/(N-k)\\),

\\[
F = \frac{CM\_{\text{trat}}}{CME} \sim F\_{k-1,\\,N-k} .
\\]

*Demostración.* (1) Dentro del grupo \\(i\\), por el teorema 2.14, \\(\sum\_j (Y\_{ij} - \overline{Y}\_{i\cdot})^2/\sigma^2 \sim \chi^2\_{n\_i - 1}\\) y es independiente de \\(\overline{Y}\_{i\cdot}\\). Como los grupos son independientes entre sí, las \\(k\\) parejas (media, suma de cuadrados) son independientes, y \\(SCE/\sigma^2\\) es suma de \\(k\\) ji cuadradas independientes con \\(\sum\_i (n\_i - 1) = N - k\\) grados de libertad, independiente de las medias de grupo.

(2) Bajo \\(H\_0\\), todas las medias son iguales a \\(\mu\\) y \\(\overline{Y}\_{i\cdot} \sim \mathcal{N}(\mu, \sigma^2/n\_i)\\). Sea \\(Z\_i = \sqrt{n\_i}(\overline{Y}\_{i\cdot} - \mu)/\sigma\\); las \\(Z\_i\\) son iid \\(\mathcal{N}(0,1)\\). Como \\(\overline{Y}\_{\cdot\cdot} = \sum\_i n\_i\overline{Y}\_{i\cdot}/N\\), un cálculo análogo al de la proposición 1.16 da

\\[
\frac{SC\_{\text{trat}}}{\sigma^2} = \sum\_{i=1}^k Z\_i^2 - \big(\mathbf{v}^\top\mathbf{Z}\big)^2, \qquad \mathbf{v} = \frac{1}{\sqrt{N}}\big(\sqrt{n\_1}, \dots, \sqrt{n\_k}\big) .
\\]

El vector \\(\mathbf{v}\\) es unitario. Si \\(A\\) es una matriz ortogonal con primer renglón \\(\mathbf{v}^\top\\) y \\(\mathbf{W} = A\mathbf{Z}\\), entonces \\(W\_1 = \mathbf{v}^\top\mathbf{Z}\\) y \\(SC\_{\text{trat}}/\sigma^2 = \sum\_{i=2}^k W\_i^2\\), que por el lema 2.15 y el teorema 2.8 tiene distribución \\(\chi^2\_{k-1}\\).

(3) Es la definición de la distribución \\(F\\) (sección 2.2.1), usando (1) y (2). \\(\blacksquare\\)

La prueba rechaza \\(H\_0\\) cuando \\(F > F\_{\alpha,\\,k-1,\\,N-k}\\); es decir, solo con valores grandes de \\(F\\). La razón es la siguiente.

**Proposición 7.18.** Sin suponer \\(H\_0\\), \\(\mathbb{E}[CME] = \sigma^2\\) y

\\[
\mathbb{E}[CM\_{\text{trat}}] = \sigma^2 + \frac{1}{k-1}\sum\_{i=1}^k n\_i\tau\_i^2 .
\\]

*Demostración.* La primera igualdad se sigue de (1) en el teorema 7.17, que no usa \\(H\_0\\). Para la segunda, se aplica \\(\mathbb{E}[W^2] = \mathrm{Var}(W) + (\mathbb{E}W)^2\\) a \\(SC\_{\text{trat}} = \sum\_i n\_i\overline{Y}\_{i\cdot}^2 - N\overline{Y}\_{\cdot\cdot}^2\\), con \\(\mathbb{E}[\overline{Y}\_{i\cdot}] = \mu\_i\\), \\(\mathrm{Var}(\overline{Y}\_{i\cdot}) = \sigma^2/n\_i\\), \\(\mathbb{E}[\overline{Y}\_{\cdot\cdot}] = \mu\\) y \\(\mathrm{Var}(\overline{Y}\_{\cdot\cdot}) = \sigma^2/N\\) (ejercicio 13). \\(\blacksquare\\)

Así, \\(CME\\) estima \\(\sigma^2\\) siempre, mientras que \\(CM\_{\text{trat}}\\) estima \\(\sigma^2\\) solo bajo \\(H\_0\\) y algo mayor en otro caso. Valores de \\(F\\) mucho menores que 1 no indican diferencias entre medias; si son extremos, sugieren revisar los supuestos o la recolección de los datos.

Los cálculos se organizan en la **tabla de análisis de varianza**:

| Fuente | Suma de cuadrados | Grados de libertad | Cuadrado medio | \\(F\\) |
|---|---|---|---|---|
| Tratamientos | \\(SC\_{\text{trat}}\\) | \\(k - 1\\) | \\(CM\_{\text{trat}}\\) | \\(CM\_{\text{trat}}/CME\\) |
| Error | \\(SCE\\) | \\(N - k\\) | \\(CME\\) | |
| Total | \\(SCT\\) | \\(N - 1\\) | | |

**Ejemplo 7.19.** Se compararon tres métodos de enseñanza (A, B, C) con cinco grupos escolares cada uno; la respuesta es el promedio del grupo en un examen común (datos ilustrativos):

| Método | Observaciones | Media |
|---|---|---|
| A | 72, 75, 70, 78, 74 | 73.8 |
| B | 80, 85, 79, 83, 82 | 81.8 |
| C | 71, 68, 74, 70, 69 | 70.4 |

La media general es \\(75.33\\). La tabla es:

| Fuente | SC | gl | CM | \\(F\\) |
|---|---|---|---|---|
| Métodos | 342.53 | 2 | 171.27 | 25.44 |
| Error | 80.80 | 12 | 6.73 | |
| Total | 423.33 | 14 | | |

Con \\(F\_{0.05,2,12} = 3.89\\), se rechaza \\(H\_0\\); el valor p es \\(4.8 \times 10^{-5}\\). La estimación de \\(\sigma\\) es \\(\sqrt{6.73} = 2.59\\).

La Figura 7.3 muestra los datos del ejemplo. Las medias de los métodos se separan de la media general mucho más de lo que se dispersan los grupos alrededor de su propia media, y ese contraste es el que mide \\(F = 25.44\\). Para el grupo de 85 puntos del método B, la desviación respecto de la media general se parte en un tramo entre métodos y otro dentro del método.

<figure class="figura">
<img src="../img/unidad7/anova-metodos.svg" alt="Promedios de los quince grupos por método, con un segmento en la media de cada método: A 73.8, B 81.8 y C 70.4, y una línea discontinua en la media general 75.33. Para el grupo de 85 del método B, una flecha larga va de la media general a la media de B (entre métodos) y otra corta de la media de B a 85 (dentro)." width="600">
<figcaption><strong>Figura 7.3.</strong> Datos del ejemplo 7.19 con las medias de cada método y la media general. Las flechas descomponen la desviación de una observación. Generada con <code>graficas/u7_anova.py</code>.</figcaption>
</figure>

### Relación con la prueba t y pasos posteriores

Con \\(k = 2\\) grupos, \\(F = T^2\\), donde \\(T\\) es el estadístico de la prueba \\(t\\) combinada, y las dos pruebas bilaterales son la misma (ejercicio 14). En este sentido, el ANOVA generaliza la prueba \\(t\\) con varianzas iguales, y hereda su supuesto: la prueba \\(F\\) es razonablemente robusta a la falta de normalidad, sobre todo con grupos de igual tamaño, pero es sensible a varianzas distintas cuando los tamaños de los grupos también lo son.

Los supuestos se revisan con los residuos \\(e\_{ij}\\): un gráfico QQ normal de los residuos y la prueba de Levene (sección 6.3) para la igualdad de varianzas. Si la normalidad es dudosa, la **prueba de Kruskal-Wallis**, que extiende la de Mann-Whitney a \\(k\\) grupos aplicando el análisis a los rangos, es la alternativa usual (`stats.kruskal`). En el ejemplo 7.19, Levene da valor p \\(0.83\\) y Kruskal-Wallis da \\(0.004\\), en acuerdo con la prueba \\(F\\).

Rechazar \\(H\_0\\) indica que no todas las medias son iguales, pero no dice cuáles difieren. Para responder se usan los **métodos de comparaciones múltiples**, que controlan la probabilidad de cometer al menos un error tipo I en el conjunto de comparaciones. El más simple es el de **Bonferroni**: si se hacen \\(m\\) comparaciones, cada una se realiza al nivel \\(\alpha/m\\); por la desigualdad de Boole, la probabilidad de algún error tipo I es a lo más \\(\alpha\\). El método de Tukey, más potente para comparar todos los pares, se estudia en el curso de Diseño de Experimentos.
