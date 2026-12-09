# Ejercicios de la Unidad 2

Los ejercicios marcados con (D) piden una demostración; los marcados con (C) requieren computadora.

## Bloque A: Muestras aleatorias y media muestral

1. Sea \\(X\_1, \dots, X\_n\\) una muestra aleatoria de \\(\mathrm{Poisson}(\lambda)\\). Calcule \\(\mathbb{P}(\overline{X} = 0)\\) y \\(\mathbb{P}(\overline{X} \le 1/n)\\) en términos de \\(n\\) y \\(\lambda\\).

2. (D) Sea \\(X\_1, \dots, X\_n\\) una muestra aleatoria con media \\(\mu\\) y varianza \\(\sigma^2\\). Pruebe que \\(\mathrm{Cov}(\overline{X}, X\_i - \overline{X}) = 0\\) para cada \\(i\\). ¿Implica esto que \\(\overline{X}\\) y \\(S^2\\) son independientes? Justifique con la sección 2.2.2.

3. (D) Pruebe que \\(S^2 = \dfrac{1}{2n(n-1)}\sum\_{i=1}^n\sum\_{j=1}^n (X\_i - X\_j)^2\\) y use esta expresión para dar otra demostración de \\(\mathbb{E}[S^2] = \sigma^2\\).

4. Una encuesta quiere estimar una proporción con error estándar a lo más de 0.02. Use la cota \\(\sqrt{p(1-p)/n} \le 1/(2\sqrt{n})\\) para determinar el tamaño de muestra mínimo que lo garantiza sin importar \\(p\\).

## Bloque B: Distribuciones ji cuadrada, t y F

5. (D) Use la generadora de momentos para probar que, si \\(V \sim \chi^2\_\nu\\), entonces \\(\mathbb{E}[V^k] = \nu(\nu+2)\cdots(\nu + 2k - 2)\\) para \\(k = 1, 2, \dots\\)

6. (D) Pruebe que, si \\(V \sim \chi^2\_\nu\\) con \\(\nu > 2\\), entonces \\(\mathbb{E}[V^{-1}] = 1/(\nu - 2)\\). *Sugerencia:* escriba la integral como una densidad \\(\chi^2\_{\nu - 2}\\) sin normalizar.

7. Con software, calcule \\(t\_{0.025, 5}\\), \\(t\_{0.025, 30}\\), \\(z\_{0.025}\\), \\(\chi^2\_{0.025, 10}\\), \\(\chi^2\_{0.975, 10}\\) y \\(F\_{0.05, 3, 12}\\). Verifique numéricamente la identidad \\(F\_{0.95, 12, 3} = 1/F\_{0.05, 3, 12}\\) y la relación \\(t\_{0.025, \nu}^2 = F\_{0.05, 1, \nu}\\).

8. (D) Deduzca la densidad de la distribución \\(F\_{\nu\_1, \nu\_2}\\) con el método del teorema 2.10: escriba \\(\mathbb{P}(F \le x) = \int\_0^\infty \mathbb{P}\big(U \le \tfrac{\nu\_1}{\nu\_2} x v\big) f\_V(v)\\, dv\\) y derive bajo el signo de integral.

9. (D) Sea \\(F \sim F\_{\nu\_1, \nu\_2}\\). Pruebe que \\(W = \dfrac{(\nu\_1/\nu\_2)F}{1 + (\nu\_1/\nu\_2)F}\\) tiene distribución \\(\mathrm{Beta}(\nu\_1/2, \nu\_2/2)\\).

## Bloque C: Muestras normales

10. (D) Sea \\(X\_1, \dots, X\_n\\) una muestra aleatoria de una población con media \\(\mu\\), varianza \\(\sigma^2\\) y cuarto momento central \\(\mu\_4 = \mathbb{E}[(X - \mu)^4] < \infty\\). Pruebe que

    \\[
\mathrm{Var}(S^2) = \frac{1}{n}\Big(\mu\_4 - \frac{n-3}{n-1}\sigma^4\Big) = \sigma^4\Big(\frac{2}{n-1} + \frac{\kappa}{n}\Big),
\\]

    donde \\(\kappa = \mu\_4/\sigma^4 - 3\\) es la curtosis en exceso. Verifique que para la normal se recupera \\(2\sigma^4/(n-1)\\).

11. Se toma una muestra de tamaño 20 de una población \\(\mathcal{N}(\mu, \sigma^2)\\). Calcule: (a) \\(\mathbb{P}(S^2/\sigma^2 < 0.5)\\); (b) \\(\mathbb{P}\big(|\overline{X} - \mu| < 0.5\\,S\big)\\); (c) el valor \\(c\\) tal que \\(\mathbb{P}(S^2 > c\\,\sigma^2) = 0.05\\).

12. (D) Sean \\(X\_1, \dots, X\_{n\_1}\\) y \\(Y\_1, \dots, Y\_{n\_2}\\) muestras independientes de \\(\mathcal{N}(\mu\_1, \sigma^2)\\) y \\(\mathcal{N}(\mu\_2, \sigma^2)\\), con la misma varianza. Sea

    \\[
S\_p^2 = \frac{(n\_1 - 1)S\_1^2 + (n\_2 - 1)S\_2^2}{n\_1 + n\_2 - 2}.
\\]

    Pruebe que \\((n\_1 + n\_2 - 2)S\_p^2/\sigma^2 \sim \chi^2\_{n\_1 + n\_2 - 2}\\) y que

    \\[
\frac{(\overline{X} - \overline{Y}) - (\mu\_1 - \mu\_2)}{S\_p\sqrt{1/n\_1 + 1/n\_2}} \sim t\_{n\_1 + n\_2 - 2}.
\\]

    Este estadístico se usa en las secciones 4.3 y 5.3.

13. (D) Escriba explícitamente la matriz de Helmert para \\(n = 3\\), verifique que es ortogonal y compruebe que \\(Y\_2^2 + Y\_3^2 = \sum\_{i=1}^3 (Z\_i - \overline{Z})^2\\).

## Bloque D: Estadísticos de orden y resultados asintóticos

14. (C) Para muestras de \\(\mathcal{N}(0,1)\\) de tamaños \\(n = 11, 51, 201\\), estime por simulación la razón \\(\mathrm{Var}(\text{mediana})/\mathrm{Var}(\overline{X})\\) y compárela con \\(\pi/2\\). Repita con una población de Laplace y comente.

15. (D) Sea \\(X\_1, \dots, X\_n\\) una muestra aleatoria de \\(\mathrm{Unif}(0, \theta)\\). Encuentre la densidad de \\(X\_{(n)}\\), calcule \\(\mathbb{E}[X\_{(n)}]\\) y pruebe que \\(\frac{n+1}{n}X\_{(n)}\\) tiene esperanza \\(\theta\\). Pruebe además que \\(n(\theta - X\_{(n)})/\theta \xrightarrow{d} \mathrm{Exp}(1)\\).

16. (D) Sea \\(\overline{X}\_n\\) la media de una muestra de \\(\mathrm{Poisson}(\lambda)\\). Use el método delta para probar que \\(\sqrt{n}\big(\sqrt{\overline{X}\_n} - \sqrt{\lambda}\big) \xrightarrow{d} \mathcal{N}(0, 1/4)\\).

17. (D) Sea \\(\hat{p}\\) la proporción de una muestra de tamaño \\(n\\). Encuentre la distribución asintótica de \\(\log\big(\hat{p}/(1 - \hat{p})\big)\\), el **logit** de \\(\hat{p}\\).

18. (C) Con \\(n = 20\\) y \\(p = 0.1\\), compare \\(\mathbb{P}(n\hat{p} \le 3)\\) exacta (binomial) con la aproximación normal sin y con corrección por continuidad. Repita con \\(p = 0.5\\). ¿Qué regla práctica de la sección 2.4.1 se viola en el primer caso?

19. (C) Diseñe una simulación para estimar \\(\mathbb{P}(R > 2)\\), donde \\(R\\) es el rango de una muestra de tamaño 10 de \\(\mathcal{N}(0,1)\\). Reporte el error estándar de Monte Carlo de su estimación con \\(B = 10\\,000\\).
