# 2.3 Estadísticos de orden

Muchos procedimientos se basan en el orden de los datos y no en sus valores: la mediana, los cuantiles, el rango, las pruebas de rangos de la Unidad 6. Su teoría parte de la distribución de los estadísticos de orden.

**Definición 2.19.** Sea \\(X\_1, \dots, X\_n\\) una muestra aleatoria. Los **estadísticos de orden** \\(X\_{(1)} \le X\_{(2)} \le \dots \le X\_{(n)}\\) son los valores de la muestra ordenados de menor a mayor. \\(X\_{(1)}\\) es el **mínimo**, \\(X\_{(n)}\\) el **máximo** y \\(R = X\_{(n)} - X\_{(1)}\\) el **rango muestral**.

En toda la sección se supone que la distribución común \\(F\\) es continua, de modo que la probabilidad de empates es cero.

---

## 2.3.1 Distribución del mínimo, del máximo y del k-ésimo estadístico de orden

**Teorema 2.20 (Máximo y mínimo).** Si \\(X\_1, \dots, X\_n\\) es una muestra aleatoria de \\(F\\),

\\[
F\_{X\_{(n)}}(x) = F(x)^n, \qquad F\_{X\_{(1)}}(x) = 1 - \big(1 - F(x)\big)^n .
\\]

Si \\(F\\) tiene densidad \\(f\\), las densidades son \\(n F(x)^{n-1} f(x)\\) y \\(n\big(1 - F(x)\big)^{n-1} f(x)\\), respectivamente.

*Demostración.* El máximo es a lo más \\(x\\) si y solo si todas las observaciones lo son: por independencia, \\(\mathbb{P}(X\_{(n)} \le x) = \prod\_i \mathbb{P}(X\_i \le x) = F(x)^n\\). El mínimo excede a \\(x\\) si y solo si todas las observaciones lo exceden: \\(\mathbb{P}(X\_{(1)} > x) = (1 - F(x))^n\\). Las densidades se obtienen derivando. \\(\blacksquare\\)

**Ejemplo 2.21.** Si \\(X\_i \sim \mathrm{Exp}(\lambda)\\), entonces \\(1 - F(x) = e^{-\lambda x}\\) y \\(\mathbb{P}(X\_{(1)} > x) = e^{-n\lambda x}\\): el mínimo de \\(n\\) exponenciales independientes es \\(\mathrm{Exp}(n\lambda)\\). Si un sistema falla cuando falla el primero de sus \\(n\\) componentes, su vida media es \\(1/(n\lambda)\\).

Para el estadístico de orden \\(k\\) se cuenta cuántas observaciones caen a la izquierda de \\(x\\).

**Teorema 2.22 (\\(k\\)-ésimo estadístico de orden).** Para \\(k = 1, \dots, n\\),

\\[
F\_{X\_{(k)}}(x) = \sum\_{j=k}^n \binom{n}{j} F(x)^j \big(1 - F(x)\big)^{n-j}.
\\]

Si \\(F\\) tiene densidad \\(f\\),

\\[
f\_{X\_{(k)}}(x) = \frac{n!}{(k-1)!\\,(n-k)!}\\, F(x)^{k-1} \big(1 - F(x)\big)^{n-k} f(x) .
\\]

*Demostración.* Sea \\(N(x) = \\#\\{i : X\_i \le x\\}\\). Como cada observación cae a la izquierda de \\(x\\) con probabilidad \\(F(x)\\), independientemente de las demás, \\(N(x) \sim \mathrm{Bin}(n, F(x))\\). Además \\(X\_{(k)} \le x\\) si y solo si al menos \\(k\\) observaciones son menores o iguales que \\(x\\), es decir, \\(N(x) \ge k\\). Esto da la primera fórmula.

Para la densidad, sea \\(u = F(x)\\) y derívese término a término con la regla de la cadena:

\\[
\frac{d}{dx}\binom{n}{j} u^j (1-u)^{n-j} = \binom{n}{j}\Big[j u^{j-1}(1-u)^{n-j} - (n-j) u^j (1-u)^{n-j-1}\Big] f(x).
\\]

Con las identidades \\(\binom{n}{j} j = n\binom{n-1}{j-1}\\) y \\(\binom{n}{j}(n-j) = n\binom{n-1}{j}\\), el término negativo del sumando \\(j\\) se cancela con el positivo del sumando \\(j+1\\). La suma es telescópica y sobrevive solo el primer término positivo, el de \\(j = k\\):

\\[
f\_{X\_{(k)}}(x) = n\binom{n-1}{k-1} u^{k-1}(1-u)^{n-k} f(x),
\\]

que es la fórmula del enunciado. \\(\blacksquare\\)

La densidad admite una lectura combinatoria que ayuda a recordarla: para que \\(X\_{(k)}\\) esté cerca de \\(x\\), una observación debe caer en \\([x, x + dx]\\) (probabilidad \\(f(x)\\,dx\\)), \\(k - 1\\) a la izquierda y \\(n - k\\) a la derecha; el coeficiente multinomial \\(n!/((k-1)!\\,1!\\,(n-k)!)\\) cuenta las maneras de asignar los papeles.

**Corolario 2.23 (Muestras uniformes).** Si \\(U\_1, \dots, U\_n\\) es una muestra aleatoria de \\(\mathrm{Unif}(0,1)\\), entonces \\(U\_{(k)} \sim \mathrm{Beta}(k, n - k + 1)\\). En particular,

\\[
\mathbb{E}[U\_{(k)}] = \frac{k}{n+1}, \qquad \mathrm{Var}(U\_{(k)}) = \frac{k(n-k+1)}{(n+1)^2(n+2)} .
\\]

*Demostración.* Con \\(F(u) = u\\) y \\(f(u) = 1\\) en \\((0,1)\\), la densidad del teorema 2.22 es \\(\frac{n!}{(k-1)!(n-k)!}u^{k-1}(1-u)^{n-k}\\), que es la densidad \\(\mathrm{Beta}(k, n-k+1)\\) porque \\(B(k, n-k+1) = (k-1)!\\,(n-k)!/n!\\). La media y la varianza son las de la beta. \\(\blacksquare\\)

Los \\(n\\) puntos uniformes dividen en promedio el intervalo \\((0,1)\\) en \\(n+1\\) partes iguales. Este hecho conecta los estadísticos de orden de cualquier población continua con los cuantiles, como sigue.

**Proposición 2.24 (Transformación integral de probabilidad).** Si \\(X\\) tiene distribución continua \\(F\\), entonces \\(F(X) \sim \mathrm{Unif}(0,1)\\). En consecuencia, si \\(X\_1, \dots, X\_n\\) es una muestra de \\(F\\), los valores \\(F(X\_{(1)}) \le \dots \le F(X\_{(n)})\\) tienen la distribución de los estadísticos de orden de una muestra uniforme, y

\\[
\mathbb{E}\big[F(X\_{(k)})\big] = \frac{k}{n+1} .
\\]

*Demostración.* Para \\(u \in (0,1)\\), \\(\mathbb{P}(F(X) \le u) = \mathbb{P}(X \le Q\_X(u)) = F(Q\_X(u)) = u\\), donde la última igualdad usa la continuidad de \\(F\\). Como \\(F\\) es no decreciente, conserva el orden. \\(\blacksquare\\)

Este resultado explica por qué el estadístico de orden \\(X\_{(k)}\\) se usa como estimador del cuantil poblacional de orden aproximado \\(k/(n+1)\\), y es la base del gráfico cuantil-cuantil de la sección 6.3: si los datos provienen de \\(F\\), los puntos \\(\big(Q\_X(k/(n+1)),\\, x\_{(k)}\big)\\) deben quedar cerca de la diagonal. También es la razón de que las pruebas de rangos de la Unidad 6 tengan la misma distribución para cualquier población continua.

**Ejemplo 2.25 (Distribución de la mediana muestral).** Sea \\(n = 2m + 1\\) impar. La mediana muestral es \\(X\_{(m+1)}\\), con densidad

\\[
f\_{X\_{(m+1)}}(x) = \frac{(2m+1)!}{(m!)^2}\\, F(x)^m \big(1 - F(x)\big)^m f(x) .
\\]

Para una muestra de tamaño 11 de \\(\mathcal{N}(0,1)\\), la probabilidad de que la mediana muestral caiga en \\([-0.5, 0.5]\\) es

\\[
\sum\_{j=6}^{11} \binom{11}{j}\Big[\Phi(0.5)^j (1 - \Phi(0.5))^{11-j} - \Phi(-0.5)^j (1 - \Phi(-0.5))^{11-j}\Big] \approx 0.823,
\\]

mientras que para la media muestral, \\(\mathbb{P}(|\overline{X}| \le 0.5) = 2\Phi(0.5\sqrt{11}) - 1 \approx 0.903\\). En poblaciones normales la media es más precisa que la mediana; cuando \\(n\\) crece, la razón entre la varianza de la mediana y la de la media tiende a \\(\pi/2 \approx 1.57\\) (ejercicio 14).
