# F. Independencia de la media y la varianza muestrales: demostraciones por cambio de variables

La demostración del teorema 2.14 en la sección 2.2.2 usa la unicidad de la función generadora de momentos conjunta (teorema 2.3), que se admitió sin demostración. Este apéndice da dos demostraciones que no la necesitan: la primera con una transformación ortogonal y el teorema de cambio de variables (teorema E.1), y la segunda con una transformación lineal más elemental. Al final se indica de dónde proviene el teorema 2.3.

En todo el apéndice \\(Z\_1, \dots, Z\_n\\) (\\(n \ge 2\\)) son iid \\(\mathcal{N}(0,1)\\), con densidad conjunta

\\[
f\_{\mathbf{Z}}(\mathbf{z}) = (2\pi)^{-n/2}\exp\Big(-\frac{1}{2}\sum\_{i=1}^n z\_i^2\Big) = (2\pi)^{-n/2}\\, e^{-\\|\mathbf{z}\\|^2/2}, \qquad \mathbf{z} \in \mathbb{R}^n .
\\]

Basta probar el teorema para las \\(Z\_i\\): si \\(X\_i = \mu + \sigma Z\_i\\), entonces \\(\overline{X} = \mu + \sigma\overline{Z}\\) y \\(S\_X^2 = \sigma^2 S\_Z^2\\).

Se usará dos veces el siguiente criterio, que es la versión para densidades de la definición de independencia (libro de *Probabilidad*, sección 3.3.5): si la densidad conjunta de un vector \\((\mathbf{U}, \mathbf{V})\\) se escribe como \\(g(\mathbf{u})\\,h(\mathbf{v})\\), entonces \\(\mathbf{U}\\) y \\(\mathbf{V}\\) son independientes; y funciones (medibles) de vectores independientes son independientes.

---

## F.1 Primera demostración: rotación ortogonal

**Lema F.1.** Si \\(A\\) es una matriz ortogonal de \\(n \times n\\) y \\(\mathbf{Y} = A\mathbf{Z}\\), entonces \\(Y\_1, \dots, Y\_n\\) son iid \\(\mathcal{N}(0,1)\\).

*Demostración.* La transformación \\(\mathbf{z} \mapsto A\mathbf{z}\\) es una biyección lineal de \\(\mathbb{R}^n\\) con inversa \\(\mathbf{y} \mapsto A^\top \mathbf{y}\\), cuyo jacobiano es \\(\det A^\top = \pm 1\\). Además \\(\\|A^\top \mathbf{y}\\| = \\|\mathbf{y}\\|\\). Por el teorema E.1,

\\[
f\_{\mathbf{Y}}(\mathbf{y}) = f\_{\mathbf{Z}}(A^\top \mathbf{y})\cdot 1 = (2\pi)^{-n/2}\\, e^{-\\|\mathbf{y}\\|^2/2} = \prod\_{i=1}^n \frac{1}{\sqrt{2\pi}}e^{-y\_i^2/2},
\\]

que es la densidad de \\(n\\) normales estándar independientes. \\(\blacksquare\\)

**La matriz de Helmert.** Sea \\(A\\) la matriz de \\(n \times n\\) cuyo primer renglón es \\(\mathbf{a}\_1 = n^{-1/2}(1, \dots, 1)\\) y cuyo renglón \\(k+1\\), para \\(k = 1, \dots, n-1\\), es

\\[
\mathbf{a}\_{k+1} = \frac{1}{\sqrt{k(k+1)}}\\,(\underbrace{1, \dots, 1}\_{k}, -k, 0, \dots, 0) .
\\]

*\\(A\\) es ortogonal.* Cada renglón es unitario: \\(\\|\mathbf{a}\_1\\|^2 = n/n = 1\\) y \\(\\|\mathbf{a}\_{k+1}\\|^2 = (k + k^2)/(k(k+1)) = 1\\). El renglón \\(\mathbf{a}\_{k+1}\\) es ortogonal a \\(\mathbf{a}\_1\\) porque sus entradas suman \\(k - k = 0\\). Si \\(1 \le j < k\\), el renglón \\(\mathbf{a}\_{j+1}\\) solo tiene entradas no nulas en las posiciones \\(1, \dots, j+1\\), y en esas posiciones \\(\mathbf{a}\_{k+1}\\) es constante (porque \\(j + 1 \le k\\)); el producto interior es, entonces, una constante por la suma de las entradas de \\(\mathbf{a}\_{j+1}\\), que es cero.

*Demostración del teorema 2.14.* Sea \\(\mathbf{Y} = A\mathbf{Z}\\) con \\(A\\) la matriz de Helmert. Por el lema F.1, \\(Y\_1, \dots, Y\_n\\) son iid \\(\mathcal{N}(0,1)\\). Además \\(Y\_1 = \mathbf{a}\_1^\top\mathbf{Z} = \sqrt{n}\\,\overline{Z}\\) y, como \\(A\\) conserva la norma,

\\[
\sum\_{i=2}^n Y\_i^2 = \sum\_{i=1}^n Z\_i^2 - Y\_1^2 = \sum\_{i=1}^n Z\_i^2 - n\overline{Z}^2 = (n-1)S\_Z^2 .
\\]

Así \\(\overline{Z} = Y\_1/\sqrt{n}\\) depende solo de \\(Y\_1\\), y \\(S\_Z^2\\) solo de \\((Y\_2, \dots, Y\_n)\\): son independientes. \\(\overline{Z} \sim \mathcal{N}(0, 1/n)\\), y \\((n-1)S\_Z^2\\) es la suma de los cuadrados de \\(n-1\\) normales estándar independientes, que es \\(\chi^2\_{n-1}\\) por el teorema 2.8. \\(\blacksquare\\)

Esta demostración solo cambia el teorema de unicidad multivariada por el teorema de cambio de variables. Por lo demás, es la misma de la sección 2.2.2.

---

## F.2 Segunda demostración: una transformación lineal elemental

La segunda demostración no requiere construir una matriz ortogonal. Sea la transformación lineal

\\[
y\_1 = \bar{z}, \qquad y\_i = z\_i - \bar{z}, \quad i = 2, \dots, n .
\\]

*Inversa y jacobiano.* Como \\(\sum\_{i=1}^n (z\_i - \bar{z}) = 0\\), se tiene \\(z\_1 - \bar{z} = -\sum\_{i=2}^n y\_i\\). Por tanto

\\[
z\_1 = y\_1 - \sum\_{i=2}^n y\_i, \qquad z\_i = y\_1 + y\_i, \quad i = 2, \dots, n .
\\]

La matriz de la transformación inversa tiene primer renglón \\((1, -1, \dots, -1)\\), y su renglón \\(i\\) (\\(i = 2, \dots, n\\)) tiene un 1 en la primera columna, un 1 en la columna \\(i\\) y ceros en las demás. Restando el primer renglón de cada uno de los demás, lo cual no altera el determinante, la matriz queda

\\[
\begin{pmatrix} 1 & -1 & -1 & \cdots & -1 \\\\ 0 & 2 & 1 & \cdots & 1 \\\\ 0 & 1 & 2 & \cdots & 1 \\\\ \vdots & & & \ddots & \vdots \\\\ 0 & 1 & 1 & \cdots & 2 \end{pmatrix},
\\]

cuyo determinante es el del bloque \\((n-1)\times(n-1)\\) de la forma \\(I + \mathbf{1}\mathbf{1}^\top\\), que vale \\(1 + (n-1) = n\\). El valor absoluto del jacobiano es, entonces, \\(n\\).

*Densidad conjunta.* Por la proposición 1.16, \\(\sum\_{i=1}^n z\_i^2 = n\bar{z}^2 + \sum\_{i=1}^n (z\_i - \bar{z})^2\\), y en términos de las nuevas variables

\\[
\sum\_{i=1}^n z\_i^2 = n y\_1^2 + \Big(\sum\_{i=2}^n y\_i\Big)^2 + \sum\_{i=2}^n y\_i^2 .
\\]

Por el teorema E.1,

\\[
f\_{\mathbf{Y}}(y\_1, \dots, y\_n) = n\\,(2\pi)^{-n/2}\\;\underbrace{e^{-n y\_1^2/2}}\_{\text{solo } y\_1}\\;\cdot\\;\underbrace{\exp\Big(-\frac{1}{2}\Big[\Big(\sum\_{i=2}^n y\_i\Big)^2 + \sum\_{i=2}^n y\_i^2\Big]\Big)}\_{\text{solo } (y\_2, \dots, y\_n)} .
\\]

La densidad se factoriza, de modo que \\(\overline{Z} = Y\_1\\) es independiente del vector \\((Y\_2, \dots, Y\_n) = (Z\_2 - \overline{Z}, \dots, Z\_n - \overline{Z})\\). Como

\\[
(n-1)S\_Z^2 = \Big(\sum\_{i=2}^n Y\_i\Big)^2 + \sum\_{i=2}^n Y\_i^2
\\]

es función de ese vector, \\(\overline{Z}\\) y \\(S\_Z^2\\) son independientes. Esto prueba el inciso (1) del teorema 2.14, y el factor \\(e^{-ny\_1^2/2}\\) muestra que \\(\overline{Z} \sim \mathcal{N}(0, 1/n)\\), que es el inciso (2).

*La distribución de \\((n-1)S\_Z^2\\).* Sea \\(Q = \sum\_{i=1}^n Z\_i^2 \sim \chi^2\_n\\). Por la identidad anterior, \\(Q = (n-1)S\_Z^2 + (\sqrt{n}\\,\overline{Z})^2\\), y los dos sumandos son independientes, con \\((\sqrt{n}\\,\overline{Z})^2 \sim \chi^2\_1\\). Por la propiedad multiplicativa de la generadora,

\\[
(1 - 2t)^{-n/2} = M\_{(n-1)S\_Z^2}(t)\\,(1 - 2t)^{-1/2}, \qquad t < 1/2,
\\]

de donde \\(M\_{(n-1)S\_Z^2}(t) = (1-2t)^{-(n-1)/2}\\). Por la unicidad **univariada** de la generadora (Teorema 4.26 de *Probabilidad*), \\((n-1)S\_Z^2 \sim \chi^2\_{n-1}\\), que es el inciso (3). \\(\blacksquare\\)

Hogg, McKean y Craig (2019, sección 3.6) presentan una variante de este argumento.

---

## F.3 Sobre el teorema de unicidad multivariada

El teorema 2.3 afirma que la generadora conjunta, cuando es finita en un entorno del origen, determina la distribución de un vector aleatorio. Su demostración pasa por la **función característica** \\(\varphi\_{\mathbf{X}}(\mathbf{t}) = \mathbb{E}[e^{i\mathbf{t}^\top\mathbf{X}}]\\) y consta de dos pasos:

1. **De la generadora a la característica.** Si \\(M\_{\mathbf{X}}\\) es finita en un entorno convexo \\(U\\) del origen de \\(\mathbb{R}^n\\), la función \\(\mathbf{s} \mapsto \mathbb{E}[e^{\mathbf{s}^\top\mathbf{X}}]\\) está definida y es analítica en el tubo \\(\\{\mathbf{s} \in \mathbb{C}^n : \mathrm{Re}\\,\mathbf{s} \in U\\}\\). Si \\(M\_{\mathbf{X}} = M\_{\mathbf{Y}}\\) en \\(U\\), las dos funciones analíticas coinciden en los puntos reales del tubo y, por el principio de identidad, en todo el tubo. Como los puntos \\(\mathbf{s} = i\mathbf{t}\\) (\\(\mathbf{t} \in \mathbb{R}^n\\)) tienen parte real \\(\mathbf{0} \in U\\), se obtiene \\(\varphi\_{\mathbf{X}} = \varphi\_{\mathbf{Y}}\\) en todo \\(\mathbb{R}^n\\).
2. **De la característica a la distribución.** La fórmula de inversión de Lévy recupera \\(\mathbb{P}(\mathbf{X} \in R)\\) para cada rectángulo \\(R\\) cuya frontera tenga probabilidad cero a partir de \\(\varphi\_{\mathbf{X}}\\); los rectángulos así determinan la distribución.

Alternativamente, el teorema de Cramér-Wold reduce el caso multivariado al univariado: la distribución de \\(\mathbf{X}\\) queda determinada por las distribuciones de todas las combinaciones lineales \\(\mathbf{t}^\top\mathbf{X}\\), y \\(M\_{\mathbf{t}^\top\mathbf{X}}(s) = M\_{\mathbf{X}}(s\mathbf{t})\\). Las demostraciones completas están en Billingsley, *Probability and Measure* (3.ª ed., 1995, secciones 26 y 29) y en Casella y Berger (2002, sección 4.6).
