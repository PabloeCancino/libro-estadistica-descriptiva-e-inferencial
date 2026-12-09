# Ejercicios de la Unidad 7

Los ejercicios marcados con (D) piden una demostración; los marcados con (C) requieren computadora.

## Bloque A: Mínimos cuadrados y Gauss-Markov

1. Para los pares \\((1, 2), (2, 3), (3, 5), (4, 4), (5, 6)\\) del ejemplo 1.30, calcule la recta de mínimos cuadrados, los residuos y \\(SCE\\). Verifique las dos ecuaciones normales.

2. (D) Pruebe que \\(\hat{\beta}\_1 = r\\, s\_Y/s\_x\\) y que la recta ajustada pasa por \\((\bar{x}, \overline{Y})\\). Si se intercambian los papeles de \\(x\\) y \\(Y\\), ¿se obtiene la misma recta? Explique el resultado con el fenómeno de **regresión a la media** que observó Galton.

3. (D) **Regresión por el origen.** En el modelo \\(Y\_i = \beta x\_i + \varepsilon\_i\\), con los supuestos (1) a (3), encuentre el estimador de mínimos cuadrados de \\(\beta\\), su varianza, y pruebe que es el MELI.

4. (D) Pruebe que \\(\hat{\beta}\_0\\) y \\(\hat{\beta}\_1\\) no están correlacionados si y solo si \\(\bar{x} = 0\\). ¿Qué sugiere esto sobre la conveniencia de centrar la variable explicativa?

5. (D) Bajo los supuestos (1) a (3), pruebe que \\(\mathbb{E}[SCE] = (n-2)\sigma^2\\). *Sugerencia:* use \\(SCE = S\_{YY} - \hat{\beta}\_1^2 S\_{xx}\\) (proposición 7.12), y calcule \\(\mathbb{E}[S\_{YY}]\\) y \\(\mathbb{E}[\hat{\beta}\_1^2]\\) con la fórmula \\(\mathbb{E}[W^2] = \mathrm{Var}(W) + (\mathbb{E}W)^2\\).

6. Un investigador puede elegir 10 valores de \\(x\\) en el intervalo \\([0, 10]\\) para estimar la pendiente con la menor varianza posible. ¿Cómo debe elegirlos? ¿Qué riesgo corre con esa elección si la relación no es lineal?

## Bloque B: Inferencia y predicción

7. Con los datos del ejemplo 7.4: (a) construya un intervalo de 95 % para \\(\beta\_0\\); (b) pruebe \\(H\_0 : \beta\_1 = 3\\) contra \\(H\_1 : \beta\_1 > 3\\); (c) obtenga el intervalo de predicción para un estudiante que estudia 8 horas.

8. (D) Pruebe que el intervalo de predicción de la proposición 7.10 tiene probabilidad de cobertura exactamente \\(1 - \alpha\\), y explique por qué no es un intervalo de confianza para un parámetro.

9. (D) Pruebe que \\(\mathrm{Var}(e\_i) = \sigma^2(1 - h\_{ii})\\) con \\(h\_{ii} = 1/n + (x\_i - \bar{x})^2/S\_{xx}\\). *Sugerencia:* escriba \\(e\_i = Y\_i - \overline{Y} - \hat{\beta}\_1(x\_i - \bar{x})\\) y use la proposición 7.5 junto con \\(\mathrm{Cov}(Y\_i, \hat{\beta}\_1) = \sigma^2 c\_i\\) y \\(\mathrm{Cov}(Y\_i, \overline{Y}) = \sigma^2/n\\). Concluya que \\(\sum\_i h\_{ii} = 2\\).

10. (D) Bajo el supuesto (4), encuentre la prueba de razón de verosimilitudes de \\(H\_0 : \beta\_1 = 0\\) y pruebe que es equivalente a la prueba \\(F\\) de la sección 7.1.4. *Sugerencia:* bajo \\(H\_0\\), el EMV de \\(\sigma^2\\) es \\(S\_{YY}/n\\).

11. (C) Genere datos con \\(Y = 1 + 0.5x^2 + \varepsilon\\), \\(x\\) entre 0 y 4, ajuste una recta y elabore la gráfica de residuos contra valores ajustados. Calcule \\(R^2\\). ¿Qué conclusión equivocada podría sacarse si solo se viera \\(R^2\\)?

12. (C) Con los datos de la práctica 7.3, ajuste la recta en el conjunto III con y sin la observación atípica. Compare pendientes, \\(R^2\\) y la estimación de \\(\sigma\\).

## Bloque C: Análisis de varianza

13. (D) Complete la demostración de la proposición 7.18.

14. (D) Para \\(k = 2\\) grupos, pruebe que el estadístico \\(F\\) del ANOVA es el cuadrado del estadístico \\(t\\) combinado de la sección 5.3.1, y que \\(CME\\) es la varianza combinada \\(S\_p^2\\).

15. Complete la siguiente tabla de ANOVA de un experimento con 4 tratamientos y 6 réplicas por tratamiento, y decida con \\(\alpha = 0.01\\):

| Fuente | SC | gl | CM | \\(F\\) |
|---|---|---|---|---|
| Tratamientos | | | 40.2 | |
| Error | 96.0 | | | |
| Total | | | | |

16. (D) En el modelo de un factor, pruebe que \\(CME\\) es el estimador insesgado de \\(\sigma^2\\) que combina las varianzas muestrales de los grupos: \\(CME = \sum\_i (n\_i - 1)S\_i^2/(N - k)\\). Construya un intervalo de confianza para \\(\mu\_1 - \mu\_2\\) que use \\(CME\\) en lugar de la varianza combinada de solo esos dos grupos. ¿Cuántos grados de libertad tiene?

17. (C) Con los datos del ejemplo 7.19, aplique la prueba de Kruskal-Wallis y compare con la prueba \\(F\\). Después cambie la observación 85 del método B por 60 y repita ambas pruebas. Comente.

18. Un estudio compara 10 dietas con pruebas \\(t\\) por pares, al nivel 0.05 cada una, y reporta las 3 comparaciones significativas. Calcule cuántas comparaciones se hicieron y cuántos falsos positivos esperaría si ninguna dieta tuviera efecto. ¿Qué nivel exigiría el método de Bonferroni a cada comparación?
