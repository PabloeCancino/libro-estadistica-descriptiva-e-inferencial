# Notación y convenciones

Este libro continúa el de *Probabilidad* (CBIMAT-234) y conserva su notación: \\((\Omega, \mathcal{F}, \mathbb{P})\\) para el espacio de probabilidad, \\(F\_X\\), \\(p\_X\\) y \\(f\_X\\) para la distribución, la masa y la densidad, \\(\mathbb{E}\\), \\(\text{Var}\\) y \\(\text{Cov}\\) para los momentos, y \\(\xrightarrow{P}\\) y \\(\xrightarrow{d}\\) para la convergencia. A continuación se fija la notación propia de la inferencia.

| Símbolo | Significado |
|---|---|
| \\(X\_1, \dots, X\_n\\) | Muestra aleatoria: variables independientes con la misma distribución \\(F\_\theta\\). |
| \\(x\_1, \dots, x\_n\\) | Valores observados de la muestra (datos). |
| \\(\theta \in \Theta\\) | Parámetro y espacio paramétrico. |
| \\(\overline{X} = \frac{1}{n}\sum\_{i=1}^n X\_i\\) | Media muestral. |
| \\(S^2 = \frac{1}{n-1}\sum\_{i=1}^n (X\_i - \overline{X})^2\\) | Varianza muestral (con divisor \\(n-1\\)). |
| \\(\hat{p}\\) | Proporción muestral. |
| \\(X\_{(1)} \le \dots \le X\_{(n)}\\) | Estadísticos de orden. |
| \\(\hat{\theta} = \hat{\theta}(X\_1, \dots, X\_n)\\) | Estimador de \\(\theta\\); su valor observado es la estimación. |
| \\(L(\theta) = L(\theta; \mathbf{x})\\), \\(\ell(\theta) = \ln L(\theta)\\) | Función de verosimilitud y log-verosimilitud. |
| \\(\text{ECM}(\hat{\theta}) = \mathbb{E}\_\theta[(\hat{\theta} - \theta)^2]\\) | Error cuadrático medio. |
| \\(I(\theta)\\), \\(I\_n(\theta) = n\,I(\theta)\\) | Información de Fisher de una observación y de la muestra. |
| \\(H\_0\\), \\(H\_1\\) | Hipótesis nula y alternativa. |
| \\(\alpha\\), \\(\beta\\), \\(\pi(\theta)\\) | Nivel de significancia, probabilidad de error tipo II y función de potencia. |
| \\(\chi^2\_\nu\\), \\(t\_\nu\\), \\(F\_{\nu\_1, \nu\_2}\\) | Distribuciones ji cuadrada, t de Student y F con los grados de libertad indicados. |

## Convención de cuantiles

> **Propuesta en consulta con el autor.** Esta sección fija la convención para todo el libro y la relaciona con los libros de Probabilidad (234) y Diseño de Experimentos (264).

**Cuantil (cola inferior).** Para \\(p \in (0,1)\\), el cuantil de orden \\(p\\) de una variable \\(X\\) es

\\[
Q\_X(p) = \inf\\{x \in \mathbb{R} : F\_X(x) \ge p\\},
\\]

la misma definición del libro de Probabilidad (Definición 3.12). Se usa para cuantiles poblacionales y muestrales, diagramas de caja y gráficos cuantil-cuantil.

**Valor crítico (cola superior).** En intervalos y pruebas se usa el subíndice de cola superior, como en el libro de Diseño de Experimentos y en Wackerly-Mendenhall-Scheaffer y Montgomery:

\\[
\mathbb{P}(Z > z\_\alpha) = \alpha, \quad \mathbb{P}(T > t\_{\alpha,\nu}) = \alpha, \quad \mathbb{P}(\chi^2\_\nu > \chi^2\_{\alpha,\nu}) = \alpha, \quad \mathbb{P}(F\_{\nu\_1,\nu\_2} > F\_{\alpha,\nu\_1,\nu\_2}) = \alpha.
\\]

**Equivalencia.** Un valor crítico es el cuantil del orden complementario:

\\[
z\_\alpha = \Phi^{-1}(1-\alpha) = Q\_Z(1-\alpha), \qquad t\_{\alpha,\nu} = Q\_{t\_\nu}(1-\alpha),
\\]

y así para las demás. Por ejemplo, \\(z\_{0.025} = Q\_Z(0.975) \approx 1.96\\). En SciPy, `stats.norm.ppf(1 - alpha)` o `stats.norm.isf(alpha)` devuelven \\(z\_\alpha\\). Para las distribuciones asimétricas el valor crítico inferior se escribe con el orden complementario: \\(\chi^2\_{1-\alpha/2,\nu}\\) deja probabilidad \\(\alpha/2\\) a su izquierda.

## Estructura de enunciados

- **Definición**, **Teorema**, **Proposición**, **Lema** y **Corolario** se numeran por sección; los resultados se acompañan de su demostración salvo indicación expresa.
- **Ejemplo** desarrolla un cálculo completo con su interpretación.
- **Laboratorio Python** reúne código ejecutable (NumPy, SciPy, statsmodels) para simular, calcular y verificar.
- El cierre de una demostración se marca con \\(\blacksquare\\).
