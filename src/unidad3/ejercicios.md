# Ejercicios de la Unidad 3

Los ejercicios marcados con (D) piden una demostración; los marcados con (C) requieren computadora.

## Bloque A: Métodos de estimación

1. Sea \\(X\_1, \dots, X\_n\\) una muestra de la densidad \\(f(x; \theta) = \theta x^{\theta - 1}\\), \\(0 < x < 1\\), \\(\theta > 0\\). Encuentre el estimador por momentos y el EMV de \\(\theta\\).

2. Sea \\(X\_1, \dots, X\_n\\) una muestra de \\(\mathrm{Geom}(p)\\) con masa \\(p(1-p)^{x-1}\\), \\(x = 1, 2, \dots\\) Encuentre el EMV de \\(p\\) y, por invariancia, el de la media \\(1/p\\).

3. Sea \\(X\_1, \dots, X\_n\\) una muestra de \\(\mathrm{Unif}(\theta - 1, \theta + 1)\\). Pruebe que cualquier valor del intervalo \\([x\_{(n)} - 1,\ x\_{(1)} + 1]\\) es un EMV de \\(\theta\\). ¿Es único el EMV?

4. Sea \\(X\_1, \dots, X\_n\\) una muestra de la densidad de Laplace \\(f(x; \theta) = \frac{1}{2}e^{-|x - \theta|}\\). Use el teorema 1.14 para probar que la mediana muestral es un EMV de \\(\theta\\).

5. Sea \\(X\_1, \dots, X\_n\\) una muestra de \\(\mathrm{Bin}(m, p)\\) con \\(m\\) conocido. Encuentre el EMV de \\(p\\) y el de \\(\mathbb{P}(X = 0) = (1-p)^m\\).

6. (D) Pruebe que la función \\(\alpha \mapsto \ln\alpha - \psi(\alpha)\\) es positiva y estrictamente decreciente en \\((0, \infty)\\), con límites \\(+\infty\\) y \\(0\\) en los extremos, y concluya que el EMV del parámetro de forma de la gamma (ejemplo 3.13) existe y es único cuando no todos los datos son iguales. *Sugerencia:* use la representación \\(\psi'(\alpha) = \sum\_{k=0}^\infty (\alpha + k)^{-2}\\) y compárela con \\(\int\_\alpha^\infty x^{-2}\\,dx\\).

7. (D) Sea \\(\tau : \Theta \to \mathbb{R}\\) cualquier función y defínase la verosimilitud inducida \\(L^\*(\eta) = \sup\\{L(\theta) : \tau(\theta) = \eta\\}\\). Pruebe que, si \\(\hat{\theta}\\) es un EMV de \\(\theta\\), entonces \\(\tau(\hat{\theta})\\) maximiza \\(L^\*\\).

## Bloque B: Sesgo, error cuadrático medio y consistencia

8. (D) Sea \\(X\_1, \dots, X\_n\\) una muestra de \\(\mathrm{Poisson}(\lambda)\\). Pruebe que \\(\overline{X}\\) y \\(S^2\\) son ambos insesgados para \\(\lambda\\). ¿Cuál tiene menor varianza? *Sugerencia:* use el ejercicio 10 de la Unidad 2 con los momentos de la Poisson.

9. Sea \\(X\_1, \dots, X\_n\\) una muestra de \\(\mathrm{Bernoulli}(p)\\). Encuentre un estimador insesgado de \\(p^2\\). *Sugerencia:* calcule \\(\mathbb{E}[T(T-1)]\\) con \\(T = \sum X\_i\\).

10. (D) Sea \\(X\_1, \dots, X\_n\\) una muestra de \\(\mathcal{N}(\mu, \sigma^2)\\). Use la distribución de \\((n-1)S^2/\sigma^2\\) para probar que

    \\[
\mathbb{E}[S] = \sigma\sqrt{\frac{2}{n-1}}\\,\frac{\Gamma(n/2)}{\Gamma((n-1)/2)} < \sigma,
\\]

    y que, sin embargo, \\(S\\) es un estimador consistente de \\(\sigma\\).

11. (D) Para la familia \\(\mathrm{Unif}(0, \theta)\\) considere los estimadores \\(cX\_{(n)}\\) con \\(c > 0\\). Encuentre el valor de \\(c\\) que minimiza el ECM y compárelo con \\(c = 1\\) y \\(c = (n+1)/n\\).

12. (D) Sea \\(X\_1, \dots, X\_n\\) una muestra con media \\(\mu\\) y varianza finita, y sea \\(\hat{\mu}\_n = \overline{X}\_n + Y\_n\\), donde \\(Y\_n\\) es independiente de la muestra, \\(\mathbb{P}(Y\_n = n) = 1/n\\) y \\(\mathbb{P}(Y\_n = 0) = 1 - 1/n\\). Pruebe que \\(\hat{\mu}\_n\\) es consistente, pero que su sesgo no tiende a cero y su ECM tiende a infinito.

13. (D) Pruebe que \\(X\_{(1)}\\) es un estimador consistente de \\(\theta\\) en el modelo con densidad \\(f(x; \theta) = e^{-(x - \theta)}\\), \\(x > \theta\\). Encuentre su sesgo y corríjalo.

## Bloque C: Suficiencia, información y eficiencia

14. Use el criterio de factorización para encontrar un estadístico suficiente en cada caso: (a) \\(\mathrm{Geom}(p)\\); (b) \\(\mathcal{N}(0, \sigma^2)\\); (c) la densidad del ejercicio 1; (d) \\(\mathrm{Unif}(\theta, \theta + 1)\\), donde el estadístico suficiente es bidimensional.

15. (D) **Teorema de Rao-Blackwell.** Sea \\(T\\) suficiente para \\(\theta\\) y sea \\(W\\) un estimador insesgado de \\(\tau(\theta)\\) con varianza finita. Defina \\(\phi(T) = \mathbb{E}[W \mid T]\\). Pruebe que \\(\phi(T)\\) es un estadístico (no depende de \\(\theta\\)), que es insesgado para \\(\tau(\theta)\\) y que \\(\mathrm{Var}\_\theta(\phi(T)) \le \mathrm{Var}\_\theta(W)\\). *Sugerencia:* use la ley de varianza total. Aplíquelo a \\(W = X\_1\\) en el modelo de Bernoulli con \\(T = \sum X\_i\\).

16. Calcule la información de Fisher \\(I(\theta)\\) y la cota de Cramér-Rao para estimadores insesgados de \\(\theta\\) en: (a) \\(\mathrm{Geom}(p)\\); (b) la densidad del ejercicio 1; (c) \\(\mathcal{N}(0, \sigma^2)\\) con parámetro \\(\sigma\\) (no \\(\sigma^2\\)). Compare (c) con la información para el parámetro \\(v = \sigma^2\\) y verifique la regla \\(I\_\sigma(\sigma) = I\_v(v)\\,(dv/d\sigma)^2\\).

17. (D) Sea \\(X\_1, \dots, X\_n\\) una muestra de \\(\mathrm{Exp}(\lambda)\\) con \\(n > 2\\). Use la distribución gamma de \\(\sum X\_i\\) para probar que \\(\frac{n-1}{\sum X\_i}\\) es insesgado para \\(\lambda\\) y que su varianza es \\(\lambda^2/(n-2)\\). Calcule su eficiencia.

18. (D) Pruebe que, en el modelo \\(\mathrm{Poisson}(\lambda)\\), el estimador \\(\overline{X}\\) alcanza la cota de Cramér-Rao verificando la condición de la proposición 3.34. ¿Existe un estimador eficiente de \\(e^{-\lambda} = \mathbb{P}(X = 0)\\)?
