# Ejercicios de la Unidad 6

Los ejercicios marcados con (D) piden una demostración; los marcados con (C) requieren computadora.

## Bloque A: Pruebas ji cuadrada

1. Un dado se lanza 120 veces y se obtienen las frecuencias 14, 22, 18, 25, 16, 25 para las caras 1 a 6. Pruebe con \\(\alpha = 0.05\\) que el dado es equilibrado. Calcule también los residuos de Pearson e identifique la cara que más contribuye al estadístico.

2. (D) Para \\(k = 2\\) categorías, pruebe que \\(X^2 = Z^2\\), donde \\(Z\\) es el estadístico de la prueba \\(z\\) para una proporción de la sección 5.3.3. Concluya que las dos pruebas bilaterales son equivalentes.

3. (D) Sea \\(h(x) = 2x\ln(x/a)\\) con \\(a > 0\\). Usando el desarrollo de Taylor de segundo orden de \\(h\\) alrededor de \\(x = a\\) y el hecho de que \\(\sum\_j (N\_j - E\_j) = 0\\), pruebe que \\(G^2 - X^2 \xrightarrow{P} 0\\) bajo \\(H\_0\\). *Sugerencia:* \\((N\_j - E\_j)/\sqrt{n}\\) está acotada en probabilidad.

4. (C) El número de accidentes por semana en un crucero durante 100 semanas fue: 0 accidentes en 42 semanas, 1 en 33, 2 en 17 y 3 o más en 8. Pruebe si los datos son compatibles con una distribución de Poisson, estimando \\(\lambda\\) (use 3 para la última clase al estimar). ¿Cuántos grados de libertad tiene la prueba?

5. (D) En una tabla \\(r \times c\\) con distribución multinomial y probabilidades \\(p\_{jl} = p\_{j\cdot}\\, p\_{\cdot l}\\), pruebe que los EMV de las marginales son \\(\hat{p}\_{j\cdot} = N\_{j\cdot}/n\\) y \\(\hat{p}\_{\cdot l} = N\_{\cdot l}/n\\). *Sugerencia:* la log-verosimilitud se separa en una suma de dos términos, y cada uno es una verosimilitud multinomial.

6. (D) En el diseño de homogeneidad, con totales por renglón \\(n\_j\\) fijos y \\(r\\) muestras multinomiales independientes de probabilidades comunes \\(\pi\_1, \dots, \pi\_c\\) bajo \\(H\_0\\), pruebe que el EMV de \\(\pi\_l\\) es \\(N\_{\cdot l}/n\\) y que las frecuencias esperadas estimadas coinciden con las del caso de independencia. Cuente los parámetros libres bajo \\(H\_0\\) y bajo la alternativa para verificar que los grados de libertad son \\((r-1)(c-1)\\).

7. (C) En la tabla del ejemplo 1.8, separada por tamaño de cálculo, aplique la prueba ji cuadrada de independencia a cada subtabla y a la tabla agregada. Explique por qué las conclusiones pueden diferir (paradoja de Simpson).

## Bloque B: Pruebas no paramétricas

8. (D) Sea \\(D\\) una variable continua y simétrica respecto al cero, y \\(\varepsilon = \mathrm{signo}(D)\\). Pruebe que \\(\varepsilon\\) y \\(\lvert D \rvert\\) son independientes y que \\(\mathbb{P}(\varepsilon = 1) = 1/2\\). *Sugerencia:* calcule \\(\mathbb{P}(\varepsilon = 1,\\, \lvert D \rvert \le t)\\).

9. Para \\(n = 4\\), enumere los \\(2^4\\) vectores de signos y obtenga la distribución exacta de \\(W^+\\). Verifique las fórmulas de la media y la varianza del teorema 6.7.

10. (D) Sean \\(R\_1, \dots, R\_{n\_1}\\) los rangos de la primera muestra en la muestra combinada. Pruebe que \\(W = \sum\_i R\_i = U + n\_1(n\_1+1)/2\\). *Sugerencia:* si \\(X\_{(i)}\\) es la \\(i\\)-ésima menor de la primera muestra, su rango es \\(i\\) más el número de observaciones de la segunda muestra menores que ella.

11. (D) Sea \\(U = \sum\_{i,j} I\_{ij}\\) con \\(I\_{ij} = \mathbf{1}\\{X\_i > Y\_j\\}\\). Bajo \\(H\_0\\), pruebe que \\(\mathbb{P}(X\_i > Y\_j,\\, X\_i > Y\_{j'}) = 1/3\\) para \\(j \ne j'\\), y que \\(\mathbb{P}(X\_i > Y\_j,\\, X\_{i'} > Y\_j) = 1/3\\) para \\(i \ne i'\\). Use estos hechos para obtener \\(\mathrm{Var}(U) = n\_1 n\_2 (n\_1 + n\_2 + 1)/12\\).

12. (C) Aplique la prueba de rangos con signo de Wilcoxon a los datos del ejemplo 4.6 para \\(H\_0 : m \le 30\\) contra \\(H\_1 : m > 30\\) y compare con la prueba \\(t\\) del ejemplo 5.16. Repita después de sustituir la mayor observación por un valor diez veces mayor. ¿Cuál de las dos pruebas cambia más?

13. Explique con un ejemplo por qué la prueba de Mann-Whitney puede rechazar \\(H\_0\\) aunque las dos poblaciones tengan la misma mediana. ¿Qué hipótesis contrasta realmente?

## Bloque C: Verificación de supuestos

14. (D) Sea \\(X\\) con distribución exponencial de media \\(\theta\\). Pruebe que su gráfico QQ contra la exponencial estándar se acerca a una recta que pasa por el origen. ¿Qué indica la pendiente? Generalice a cualquier familia de escala.

15. (C) Genere muestras de tamaño 40 de una distribución lognormal y elabore su gráfico QQ normal antes y después de aplicar logaritmos. Calcule el estadístico de Shapiro-Wilk en ambos casos.

16. Un analista tiene \\(n = 5000\\) registros de estatura, obtiene \\(p = 0.002\\) en la prueba de Shapiro-Wilk y concluye que no puede construir un intervalo \\(t\\) para la media. Evalúe el razonamiento.

17. (C) Para los tiempos de secado del ejemplo 6.11, elabore los gráficos QQ de cada pintura, aplique la prueba de Levene y decida, con argumentos, entre la prueba \\(t\\) combinada, la de Welch y la de Mann-Whitney.
