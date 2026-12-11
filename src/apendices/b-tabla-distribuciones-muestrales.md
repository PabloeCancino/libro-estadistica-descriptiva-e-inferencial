# B. Tabla sinóptica de distribuciones y procedimientos

Este apéndice resume en tablas los resultados de las unidades 2 a 7. Sirve como formulario de consulta; las condiciones exactas de cada resultado están en la sección que se indica. La notación de cuantiles es la del libro: \\(z\_\alpha\\), \\(t\_{\alpha,\nu}\\), \\(\chi^2\_{\alpha,\nu}\\) y \\(F\_{\alpha,\nu\_1,\nu\_2}\\) son valores críticos de **cola superior** \\(\alpha\\). En SciPy se obtienen con `isf(alpha)`, o con `ppf(1 - alpha)`. La tabla de las familias de distribuciones de probabilidad, con sus densidades, momentos y generadoras, está en el apéndice B del libro de *Probabilidad*.

---

## B.1 Distribuciones muestrales

En esta tabla, \\(X\_1, \dots, X\_n\\) es una muestra de \\(\mathcal{N}(\mu, \sigma^2)\\) y, cuando aparece, \\(Y\_1, \dots, Y\_{n\_2}\\) es una muestra de \\(\mathcal{N}(\mu\_2, \sigma\_2^2)\\), independiente de la primera.

| Estadístico | Distribución | Referencia |
|---|---|---|
| \\(\overline{X}\\) | \\(\mathcal{N}(\mu, \sigma^2/n)\\) | teorema 2.14 |
| \\((n-1)S^2/\sigma^2\\) | \\(\chi^2\_{n-1}\\), independiente de \\(\overline{X}\\) | teorema 2.14 |
| \\((\overline{X} - \mu)/(S/\sqrt{n})\\) | \\(t\_{n-1}\\) | corolario 2.16 |
| \\((S\_1^2/\sigma\_1^2)/(S\_2^2/\sigma\_2^2)\\) | \\(F\_{n\_1-1,\\,n\_2-1}\\) | corolario 2.17 |
| \\(\dfrac{(\overline{X} - \overline{Y}) - (\mu\_1 - \mu\_2)}{S\_p\sqrt{1/n\_1 + 1/n\_2}}\\), si \\(\sigma\_1 = \sigma\_2\\) | \\(t\_{n\_1+n\_2-2}\\) | sección 4.3.1 |
| \\((\overline{X}\_n - \mu)/(S\_n/\sqrt{n})\\), población cualquiera con varianza finita | \\(\to \mathcal{N}(0,1)\\) en distribución | teorema 2.26 |
| \\(U\_{(k)}\\), muestra de \\(\mathrm{Unif}(0,1)\\) | \\(\mathrm{Beta}(k,\\, n-k+1)\\) | corolario 2.23 |
| \\(\sqrt{n}\\,(\hat{\theta}\_{\mathrm{MV}} - \theta)\\), modelo regular | \\(\to \mathcal{N}\big(0,\\, 1/I(\theta)\big)\\) | sección 4.4.1 |

Relaciones útiles entre las tres distribuciones: si \\(T \sim t\_\nu\\), entonces \\(T^2 \sim F\_{1,\nu}\\); si \\(F \sim F\_{\nu\_1,\nu\_2}\\), entonces \\(1/F \sim F\_{\nu\_2,\nu\_1}\\), de donde \\(F\_{1-\alpha,\nu\_1,\nu\_2} = 1/F\_{\alpha,\nu\_2,\nu\_1}\\); y \\(t\_\nu \to \mathcal{N}(0,1)\\) cuando \\(\nu \to \infty\\).

---

## B.2 Estimadores de máxima verosimilitud e información de Fisher

Para una observación; con \\(n\\) observaciones la información es \\(nI(\theta)\\) y la cota de Cramér-Rao para estimadores insesgados es \\(1/(nI(\theta))\\).

| Modelo | Parámetro | EMV | \\(I(\theta)\\) | ¿Alcanza la cota? |
|---|---|---|---|---|
| \\(\mathrm{Bernoulli}(p)\\) | \\(p\\) | \\(\overline{X}\\) | \\(1/(p(1-p))\\) | sí |
| \\(\mathrm{Poisson}(\lambda)\\) | \\(\lambda\\) | \\(\overline{X}\\) | \\(1/\lambda\\) | sí |
| \\(\mathrm{Exp}(\lambda)\\) (tasa) | \\(\lambda\\) | \\(1/\overline{X}\\) | \\(1/\lambda^2\\) | no (es sesgado) |
| \\(\mathcal{N}(\mu, \sigma^2)\\), \\(\sigma\\) conocida | \\(\mu\\) | \\(\overline{X}\\) | \\(1/\sigma^2\\) | sí |
| \\(\mathcal{N}(\mu, \sigma^2)\\), \\(\mu\\) conocida | \\(\sigma^2\\) | \\(\frac{1}{n}\sum (X\_i - \mu)^2\\) | \\(1/(2\sigma^4)\\) | sí |
| \\(\mathcal{N}(\mu, \sigma^2)\\), ambos desconocidos | \\(\sigma^2\\) | \\(\frac{1}{n}\sum (X\_i - \overline{X})^2\\) | \\(1/(2\sigma^4)\\) (matriz diagonal) | sesgado; \\(S^2\\) es insesgado |
| \\(\mathrm{Unif}(0, \theta)\\) | \\(\theta\\) | \\(X\_{(n)}\\) | no regular | la cota no se aplica |

---

## B.3 Intervalos de confianza

En todos los casos el nivel es \\(1 - \alpha\\); los marcados con (a) son de nivel aproximado.

| Parámetro | Supuestos | Intervalo | Sección |
|---|---|---|---|
| \\(\mu\\) | normal, \\(\sigma\\) conocida | \\(\overline{X} \pm z\_{\alpha/2}\\,\sigma/\sqrt{n}\\) | 4.2.1 |
| \\(\mu\\) | normal, \\(\sigma\\) desconocida | \\(\overline{X} \pm t\_{\alpha/2,\\,n-1}\\,S/\sqrt{n}\\) | 4.2.1 |
| \\(\mu\\) (a) | \\(n\\) grande, varianza finita | \\(\overline{X} \pm z\_{\alpha/2}\\,S/\sqrt{n}\\) | 4.2.1 |
| \\(\sigma^2\\) | normal | \\(\left[\dfrac{(n-1)S^2}{\chi^2\_{\alpha/2,\\,n-1}},\ \dfrac{(n-1)S^2}{\chi^2\_{1-\alpha/2,\\,n-1}}\right]\\) | 4.2.2 |
| \\(p\\) (a) | Bernoulli, Wald | \\(\hat{p} \pm z\_{\alpha/2}\sqrt{\hat{p}(1-\hat{p})/n}\\) | 4.2.3 |
| \\(p\\) (a) | Bernoulli, Wilson | \\(\dfrac{\hat{p} + \frac{z^2}{2n} \pm z\sqrt{\frac{\hat{p}(1-\hat{p})}{n} + \frac{z^2}{4n^2}}}{1 + z^2/n}\\), con \\(z = z\_{\alpha/2}\\) | 4.2.3 |
| \\(\mu\_1 - \mu\_2\\) | normales, \\(\sigma\_1 = \sigma\_2\\) | \\((\overline{X} - \overline{Y}) \pm t\_{\alpha/2,\\,n\_1+n\_2-2}\\,S\_p\sqrt{1/n\_1 + 1/n\_2}\\) | 4.3.1 |
| \\(\mu\_1 - \mu\_2\\) (a) | normales, Welch | \\((\overline{X} - \overline{Y}) \pm t\_{\alpha/2,\\,\nu}\sqrt{S\_1^2/n\_1 + S\_2^2/n\_2}\\), \\(\nu\\) de Satterthwaite | 4.3.1 |
| \\(\mu\_D\\) | pares, diferencias normales | \\(\overline{D} \pm t\_{\alpha/2,\\,n-1}\\,S\_D/\sqrt{n}\\) | 4.3.1 |
| \\(\sigma\_1^2/\sigma\_2^2\\) | normales | \\(\left[\dfrac{S\_1^2}{S\_2^2}\dfrac{1}{F\_{\alpha/2,\\,n\_1-1,\\,n\_2-1}},\ \dfrac{S\_1^2}{S\_2^2}F\_{\alpha/2,\\,n\_2-1,\\,n\_1-1}\right]\\) | 4.3.2 |
| \\(p\_1 - p\_2\\) (a) | Bernoulli, Wald | \\((\hat{p}\_1 - \hat{p}\_2) \pm z\_{\alpha/2}\sqrt{\frac{\hat{p}\_1(1-\hat{p}\_1)}{n\_1} + \frac{\hat{p}\_2(1-\hat{p}\_2)}{n\_2}}\\) | 4.3.3 |
| \\(\theta\\) (a) | modelo regular, Wald | \\(\hat{\theta}\_{\mathrm{MV}} \pm z\_{\alpha/2}/\sqrt{nI(\hat{\theta}\_{\mathrm{MV}})}\\) | 4.4.1 |
| \\(\beta\_1\\) | regresión, errores normales | \\(\hat{\beta}\_1 \pm t\_{\alpha/2,\\,n-2}\\,S/\sqrt{S\_{xx}}\\) | 7.1.3 |
| \\(\mu(x\_0)\\) | regresión, errores normales | \\(\hat{\mu}(x\_0) \pm t\_{\alpha/2,\\,n-2}\\,S\sqrt{h\_0}\\) | 7.1.3 |
| \\(Y\_0\\) (predicción) | regresión, errores normales | \\(\hat{\mu}(x\_0) \pm t\_{\alpha/2,\\,n-2}\\,S\sqrt{1 + h\_0}\\) | 7.1.3 |

Aquí \\(S\_p^2 = \big((n\_1 - 1)S\_1^2 + (n\_2 - 1)S\_2^2\big)/(n\_1 + n\_2 - 2)\\) y \\(h\_0 = 1/n + (x\_0 - \bar{x})^2/S\_{xx}\\).

**Tamaño de muestra** (sección 4.4.2). Para estimar \\(\mu\\) con margen de error \\(E\\): \\(n \ge (z\_{\alpha/2}\\,\sigma/E)^2\\). Para estimar \\(p\\): \\(n \ge z\_{\alpha/2}^2\\, p^\*(1-p^\*)/E^2\\), con \\(p^\* = 1/2\\) si no hay información previa. Para una prueba de nivel \\(\alpha\\) y potencia \\(1 - \beta\\) que detecte una diferencia \\(\delta\\) en la media (sección 5.4.2): \\(n \ge \big((z\_{\alpha} + z\_{\beta})\\,\sigma/\delta\big)^2\\) en el caso unilateral, con \\(z\_{\alpha/2}\\) en lugar de \\(z\_\alpha\\) en el bilateral.

---

## B.4 Pruebas de hipótesis

| Hipótesis nula | Estadístico | Distribución bajo \\(H\_0\\) | SciPy | Sección |
|---|---|---|---|---|
| \\(\mu = \mu\_0\\) (normal) | \\(T = (\overline{X} - \mu\_0)/(S/\sqrt{n})\\) | \\(t\_{n-1}\\) | `ttest_1samp` | 5.3.1 |
| \\(\mu\_1 = \mu\_2\\) (normales, \\(\sigma\_1 = \sigma\_2\\)) | \\(T\\) combinado | \\(t\_{n\_1+n\_2-2}\\) | `ttest_ind` | 5.3.1 |
| \\(\mu\_1 = \mu\_2\\) (normales, Welch) | \\(T\\) de Welch | aprox. \\(t\_\nu\\) | `ttest_ind(..., equal_var=False)` | 5.3.1 |
| \\(\mu\_D = 0\\) (pares) | \\(T\\) de las diferencias | \\(t\_{n-1}\\) | `ttest_rel` | 5.3.1 |
| \\(\sigma^2 = \sigma\_0^2\\) (normal) | \\((n-1)S^2/\sigma\_0^2\\) | \\(\chi^2\_{n-1}\\) | `chi2.sf` | 5.3.2 |
| \\(\sigma\_1^2 = \sigma\_2^2\\) (normales) | \\(S\_1^2/S\_2^2\\) | \\(F\_{n\_1-1,\\,n\_2-1}\\) | `f.sf` | 5.3.2 |
| \\(p = p\_0\\) | \\((\hat{p} - p\_0)/\sqrt{p\_0(1-p\_0)/n}\\) | aprox. \\(\mathcal{N}(0,1)\\); exacta binomial | `binomtest` | 5.3.3 |
| \\(p\_1 = p\_2\\) | \\(z\\) con \\(\hat{p}\\) combinada | aprox. \\(\mathcal{N}(0,1)\\) | cálculo manual con `norm.sf` | 5.3.3 |
| \\(\theta = \theta\_0\\) (RV) | \\(-2\ln\Lambda\\) | aprox. \\(\chi^2\_r\\) (Wilks) | cálculo manual con `chi2.sf` | 5.2.2 |
| bondad de ajuste, \\(k\\) clases | \\(X^2 = \sum (N\_j - E\_j)^2/E\_j\\) | aprox. \\(\chi^2\_{k-1-m}\\) | `chisquare(..., ddof=m)` | 6.1 |
| independencia u homogeneidad \\(r \times c\\) | \\(X^2\\) con \\(\hat{E}\_{jl} = N\_{j\cdot}N\_{\cdot l}/n\\) | aprox. \\(\chi^2\_{(r-1)(c-1)}\\) | `chi2_contingency(..., correction=False)` | 6.1 |
| mediana \\(= m\_0\\) | número de signos positivos | \\(\mathrm{Bin}(n, 1/2)\\) | `binomtest` | 6.2.1 |
| simetría respecto a \\(m\_0\\) | \\(W^+\\) de Wilcoxon | exacta tabulada; media \\(n(n+1)/4\\) | `wilcoxon` | 6.2.2 |
| \\(F = G\\) | \\(U\\) de Mann-Whitney | exacta tabulada; media \\(n\_1 n\_2/2\\) | `mannwhitneyu` | 6.2.3 |
| normalidad | \\(W\\) de Shapiro-Wilk | tabulada | `shapiro` | 6.3.1 |
| varianzas iguales en \\(k\\) grupos | Levene | aprox. \\(F\\) | `levene` | 6.3.1 |
| \\(\beta\_1 = 0\\) | \\(\hat{\beta}\_1/\mathrm{ee}(\hat{\beta}\_1)\\), o \\(F = SCR/CME\\) | \\(t\_{n-2}\\), o \\(F\_{1,\\,n-2}\\) | `linregress` | 7.1.3 |
| \\(\mu\_1 = \dots = \mu\_k\\) | \\(F = CM\_{\text{trat}}/CME\\) | \\(F\_{k-1,\\,N-k}\\) | `f_oneway` | 7.2.2 |
| \\(k\\) distribuciones iguales | Kruskal-Wallis | aprox. \\(\chi^2\_{k-1}\\) | `kruskal` | 7.2.2 |

Todas las funciones están en `scipy.stats`. En tablas \\(2 \times 2\\), `chi2_contingency` aplica por omisión la corrección de Yates (sección 6.1); con `correction=False` se obtiene el \\(X^2\\) de Pearson de la tabla. En la prueba bilateral, que es la opción por omisión, `wilcoxon` da el valor p bilateral correcto, pero devuelve como estadístico \\(\min(W^+, W^-)\\) y no \\(W^+\\). Con `alternative='greater'` o `alternative='less'` devuelve \\(W^+\\), junto con el valor p unilateral de esa alternativa; para la prueba bilateral, \\(W^+\\) se obtiene aparte, sumando los rangos de las diferencias positivas. En una prueba unilateral los valores críticos son \\(z\_\alpha\\), \\(t\_{\alpha,\nu}\\), etcétera; en una bilateral, \\(z\_{\alpha/2}\\), \\(t\_{\alpha/2,\nu}\\). Por la dualidad de la sección 5.4.1, la prueba bilateral de nivel \\(\alpha\\) rechaza \\(H\_0 : \theta = \theta\_0\\) si y solo si \\(\theta\_0\\) queda fuera del intervalo de nivel \\(1 - \alpha\\) construido con el mismo pivote.

---

## B.5 Mapa para elegir una prueba

Las Figuras B.1 y B.2 orientan la elección de una prueba a partir de la pregunta y de la forma en que se obtuvieron los datos. Son un índice de la tabla B.4, no un sustituto de las secciones: cada hoja lleva a la sección donde se deducen la prueba y sus condiciones. Responder «sí» a una pregunta sobre supuestos exige revisarlos con las herramientas de la sección 6.3, y qué tan grande debe ser \\(n\\) para apoyarse en el teorema central del límite depende de la asimetría de la población (sección 2.4.1); no hay un umbral fijo.

<figure class="figura">

```mermaid
flowchart TD
  accTitle: Mapa para elegir una prueba sobre medias o ubicación
  accDescr: Con una muestra, la prueba t o las pruebas de signos y de Wilcoxon. Con dos muestras pareadas, la t pareada o Wilcoxon sobre las diferencias. Con dos muestras independientes, la t de Welch o Mann-Whitney. Con tres o más grupos independientes, el ANOVA o Kruskal-Wallis.
  M{"¿Cuántas muestras<br/>y de qué tipo?"}
  M -->|"Una"| M1{"¿Normalidad razonable<br/>o n grande?"}
  M -->|"Dos, pareadas"| M2{"¿Diferencias normales<br/>o n grande?"}
  M -->|"Dos, independientes"| M3{"¿Normalidad razonable<br/>o n grandes?"}
  M -->|"k ≥ 3, independientes"| M4{"¿Normalidad y<br/>varianza común?"}
  M1 -->|Sí| T1["t de una muestra<br/><small>5.3.1</small>"]
  M1 -->|No| N1["Signos o Wilcoxon<br/><small>6.2.1 y 6.2.2</small>"]
  M2 -->|Sí| T2["t pareada<br/><small>5.3.1</small>"]
  M2 -->|No| N2["Wilcoxon sobre<br/>las diferencias<br/><small>6.2.2</small>"]
  M3 -->|Sí| T3["t de Welch<br/><small>5.3.1</small>"]
  M3 -->|No| N3["Mann-Whitney<br/><small>6.2.3</small>"]
  M4 -->|Sí| T4["ANOVA de un factor<br/><small>7.2.2</small>"]
  M4 -->|No| N4["Kruskal-Wallis<br/><small>7.2.2</small>"]
  click T1 "../unidad5/03-pruebas-para-una-y-dos-poblaciones.html" "Ir a la sección 5.3"
  click T2 "../unidad5/03-pruebas-para-una-y-dos-poblaciones.html" "Ir a la sección 5.3"
  click T3 "../unidad5/03-pruebas-para-una-y-dos-poblaciones.html" "Ir a la sección 5.3"
  click N1 "../unidad6/02-pruebas-no-parametricas.html" "Ir a la sección 6.2"
  click N2 "../unidad6/02-pruebas-no-parametricas.html" "Ir a la sección 6.2"
  click N3 "../unidad6/02-pruebas-no-parametricas.html" "Ir a la sección 6.2"
  click T4 "../unidad7/02-analisis-de-varianza-de-un-factor.html" "Ir a la sección 7.2"
  click N4 "../unidad7/02-analisis-de-varianza-de-un-factor.html" "Ir a la sección 7.2"
```

<figcaption><strong>Figura B.1.</strong> Pruebas sobre medias o ubicación. Cada hoja es un enlace a la sección donde se desarrolla la prueba.</figcaption>
</figure>

<figure class="figura">

```mermaid
flowchart TD
  accTitle: Mapa para elegir una prueba sobre proporciones, varianzas, variables categóricas o relación lineal
  accDescr: Proporciones, sección 5.3.3. Varianzas, pruebas ji cuadrada y F de la sección 5.3.2. Una variable categórica contra un modelo, bondad de ajuste. Dos variables categóricas, independencia u homogeneidad. Relación lineal entre dos variables numéricas, prueba de beta uno igual a cero.
  Q{"¿Sobre qué es<br/>la hipótesis?"}
  Q -->|"Una o dos proporciones"| P["Pruebas para proporciones<br/><small>5.3.3</small>"]
  Q -->|"Una o dos varianzas"| V["Pruebas χ² y F<br/><small>5.3.2 · exigen normalidad</small>"]
  Q -->|"Una variable categórica<br/>contra un modelo"| B["Bondad de ajuste<br/><small>6.1.1</small>"]
  Q -->|"Dos variables categóricas"| C{"¿Tamaños de grupo<br/>fijados de antemano?"}
  C -->|No| CI["Independencia<br/><small>6.1.2</small>"]
  C -->|Sí| CH["Homogeneidad<br/><small>6.1.2</small>"]
  Q -->|"Relación lineal entre<br/>dos variables numéricas"| R["Prueba de β₁ = 0<br/><small>7.1.3</small>"]
  click P "../unidad5/03-pruebas-para-una-y-dos-poblaciones.html" "Ir a la sección 5.3"
  click V "../unidad5/03-pruebas-para-una-y-dos-poblaciones.html" "Ir a la sección 5.3"
  click B "../unidad6/01-pruebas-ji-cuadrada.html" "Ir a la sección 6.1"
  click CI "../unidad6/01-pruebas-ji-cuadrada.html" "Ir a la sección 6.1"
  click CH "../unidad6/01-pruebas-ji-cuadrada.html" "Ir a la sección 6.1"
  click R "../unidad7/01-regresion-lineal-simple.html" "Ir a la sección 7.1"
```

<figcaption><strong>Figura B.2.</strong> Pruebas sobre proporciones, varianzas, variables categóricas y relación lineal. Cada hoja es un enlace a la sección correspondiente.</figcaption>
</figure>

Tres precisiones sobre los mapas:

- Para dos muestras independientes la hoja es la prueba de Welch, que la sección 5.3.1 recomienda por omisión; la prueba combinada solo se justifica si hay razones para suponer \\(\sigma\_1 = \sigma\_2\\).
- Las pruebas de rangos no contrastan la misma hipótesis que las paramétricas que sustituyen. La de Wilcoxon supone simetría alrededor de \\(m\_0\\), y la de Mann-Whitney contrasta la igualdad de las dos distribuciones (tabla B.4).
- Las pruebas para varianzas de la sección 5.3.2 no son robustas: con poblaciones no normales su nivel real puede alejarse mucho del nominal. La igualdad de varianzas entre grupos se revisa mejor con la prueba de Levene (sección 6.3).
