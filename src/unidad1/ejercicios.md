# Ejercicios de la Unidad 1

Los ejercicios marcados con (D) piden una demostración; los marcados con (C) requieren computadora.

## Bloque A: Datos categóricos

1. Clasifique cada variable como nominal, ordinal, discreta o continua, y justifique: (a) código postal; (b) número de materias reprobadas; (c) nivel socioeconómico (bajo, medio, alto); (d) tiempo para resolver un examen; (e) calificación final en escala de 0 a 100 con un decimal.

2. (D) Sea \\(P\_n\\) la distribución empírica de la proposición 1.4. Demuestre que, para cualesquiera \\(A, B \subseteq \mathcal{X}\\), \\(P\_n(A \cup B) = P\_n(A) + P\_n(B) - P\_n(A \cap B)\\), usando solo el conteo de observaciones.

3. En una tabla de contingencia \\(2 \times 2\\) con frecuencias \\(n\_{11}, n\_{12}, n\_{21}, n\_{22}\\), todas positivas, demuestre (D) que las distribuciones condicionales de \\(Y\\) dado \\(X\\) coinciden si y solo si \\(n\_{11} n\_{22} = n\_{12} n\_{21}\\). Concluya que la **razón de momios** \\(\dfrac{n\_{11} n\_{22}}{n\_{12} n\_{21}}\\) vale 1 exactamente en el caso de independencia empírica.

4. Construya una tabla con dos departamentos y dos grupos de aspirantes en la que cada departamento admita a una proporción mayor de mujeres que de hombres, pero en el total se admita a una proporción mayor de hombres. Explique qué condición de la proposición 1.9 se viola.

## Bloque B: Datos cuantitativos

5. (D) Demuestre que \\(\sum\_{i=1}^n (x\_i - \bar{x}) = 0\\) y que, para cualesquiera constantes \\(c\\), \\(\sum\_{i=1}^n (x\_i - c)^2 = \sum\_{i=1}^n (x\_i - \bar{x})^2 + n(\bar{x} - c)^2\\).

6. (D) Pruebe que la desviación media absoluta respecto a la mediana nunca excede a la desviación media absoluta respecto a la media, \\(\frac{1}{n}\sum |x\_i - \bar{x}|\\).

7. (D) Sea \\(\bar{x}\_n\\) la media de \\(x\_1, \dots, x\_n\\) y sea \\(x\_{n+1}\\) un dato nuevo. Pruebe las fórmulas de actualización

   \\[
\bar{x}\_{n+1} = \bar{x}\_n + \frac{x\_{n+1} - \bar{x}\_n}{n+1}, \qquad \sum\_{i=1}^{n+1} (x\_i - \bar{x}\_{n+1})^2 = \sum\_{i=1}^{n} (x\_i - \bar{x}\_n)^2 + \frac{n}{n+1}(x\_{n+1} - \bar{x}\_n)^2 .
\\]

   Estas son la base del algoritmo de Welford.

8. (D) Demuestre que \\(s \le \dfrac{x\_{(n)} - x\_{(1)}}{2}\sqrt{\dfrac{n}{n-1}}\\). *Sugerencia:* use el teorema 1.14 con \\(c\\) igual al punto medio del rango.

9. Sean los datos \\(0, 1, 5, 6, 7, 8, 9, 30\\) y sea \\(y\_i = -x\_i\\). Con la definición 1.20, calcule el RIC de \\(x\\) y el de \\(y\\), y verifique que son distintos. (C) Repita el cálculo con `np.quantile(..., method="linear")` y explique por qué ahí sí coinciden.

10. (D) Use la proposición 1.17 para probar que, en cualquier conjunto de datos no constante, a lo más uno de cada nueve valores está a tres o más desviaciones estándar de la media. Compare con la proporción correspondiente en una distribución normal.

11. Un grupo de 30 estudiantes tiene media 7.2 y desviación estándar 1.1 en una escala de 0 a 10. El profesor decide reescalar las calificaciones a la escala de 0 a 100 y sumar 5 puntos a todos. Calcule la nueva media, la nueva desviación estándar, la nueva asimetría y el nuevo RIC en términos de los anteriores.

12. (C) Genere una muestra de tamaño 1000 de una distribución \\(t\\) de Student con 3 grados de libertad. Calcule la proporción de datos fuera de las cercas de Tukey y compárela con el valor 0.7 % del ejemplo 1.23. Interprete la diferencia en términos de la curtosis.

## Bloque C: Datos bivariados

13. (D) Demuestre que \\(r = \dfrac{1}{n-1}\sum\_{i=1}^n z\_{x,i}\\, z\_{y,i}\\) y que \\(\dfrac{1}{n-1}\sum\_{i=1}^n (z\_{x,i} - z\_{y,i})^2 = 2(1 - r)\\). Deduzca de esta identidad otra demostración de que \\(r \le 1\\) y de que \\(r = 1\\) implica \\(z\_{x,i} = z\_{y,i}\\) para todo \\(i\\).

14. Construya un conjunto de cinco pares con \\(r = 0\\) en el que \\(y\\) sea función de \\(x\\), distinto del de la sección 1.3.2.

15. (C) Para los conjuntos del cuarteto de Anscombe, elimine en el tercero el punto atípico y recalcule \\(r\\). Haga lo mismo con el punto \\((19, 12.50)\\) del cuarto. Comente.

## Bloque D: Diseño de estudios

16. (D) En una m.a.s. sin reemplazo de tamaño \\(n\\) de una población de tamaño \\(N\\), sea \\(I\_u\\) la indicadora de que la unidad \\(u\\) está en la muestra. Use la proposición 1.33 para calcular \\(\mathrm{Var}(I\_u)\\) y \\(\mathrm{Cov}(I\_u, I\_v)\\) con \\(u \ne v\\), y verifique que \\(\mathrm{Var}\left(\sum\_u I\_u\right) = 0\\). ¿Por qué debía ser así?

17. Un periódico invita a sus lectores a votar en línea sobre una reforma y recibe 15 000 respuestas, 78 % en contra. Identifique las fuentes de sesgo y explique por qué el gran número de respuestas no garantiza una buena estimación.

18. Un estudio encuentra que los estudiantes que desayunan obtienen mejores calificaciones. Proponga dos variables de confusión plausibles y diseñe un experimento que permita estudiar el efecto del desayuno, señalando cómo aplica cada uno de los cuatro principios del diseño.
