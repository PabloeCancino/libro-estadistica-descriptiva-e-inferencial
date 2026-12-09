# E. Densidades t y F por el método del jacobiano

En la sección 2.2.1 las densidades de las distribuciones \\(t\\) y \\(F\\) se dedujeron condicionando en la variable ji cuadrada del denominador, con herramientas de una sola variable. Este apéndice presenta la deducción clásica, que usa el teorema de cambio de variables en dos dimensiones del Cálculo Superior. Ambos caminos llevan a la misma integral; el del jacobiano muestra además la densidad conjunta de la que proviene.

---

## E.1 El teorema de cambio de variables

**Teorema E.1.** Sea \\(\mathbf{X} = (X\_1, \dots, X\_k)\\) un vector aleatorio con densidad \\(f\_{\mathbf{X}}\\) que se anula fuera de un abierto \\(D \subseteq \mathbb{R}^k\\). Sea \\(\mathbf{g} : D \to E\\) una biyección entre abiertos, de clase \\(C^1\\), cuya inversa \\(\mathbf{h} = \mathbf{g}^{-1}\\) también es de clase \\(C^1\\). Entonces \\(\mathbf{Y} = \mathbf{g}(\mathbf{X})\\) tiene densidad

\\[
f\_{\mathbf{Y}}(\mathbf{y}) = f\_{\mathbf{X}}\big(\mathbf{h}(\mathbf{y})\big)\\, \big|J\_{\mathbf{h}}(\mathbf{y})\big|, \qquad \mathbf{y} \in E,
\\]

y \\(f\_{\mathbf{Y}}(\mathbf{y}) = 0\\) fuera de \\(E\\), donde \\(J\_{\mathbf{h}}(\mathbf{y}) = \det\big(\partial h\_i/\partial y\_j\big)\\) es el jacobiano de la transformación inversa.

*Demostración.* Para todo boreliano \\(B \subseteq E\\), la fórmula de cambio de variables de la integral múltiple da

\\[
\mathbb{P}(\mathbf{Y} \in B) = \mathbb{P}\big(\mathbf{X} \in \mathbf{h}(B)\big) = \int\_{\mathbf{h}(B)} f\_{\mathbf{X}}(\mathbf{x})\\, d\mathbf{x} = \int\_B f\_{\mathbf{X}}\big(\mathbf{h}(\mathbf{y})\big)\\, |J\_{\mathbf{h}}(\mathbf{y})|\\, d\mathbf{y} .
\\]

Como esto vale para todo \\(B\\), el integrando es una densidad de \\(\mathbf{Y}\\). \\(\blacksquare\\)

El caso \\(k = 1\\) es la fórmula \\(f\_Y(y) = f\_X(h(y))\\,|h'(y)|\\) del libro de *Probabilidad*. Cuando solo interesa una función real \\(Y\_1 = g\_1(\mathbf{X})\\), se completa con variables auxiliares \\(Y\_2, \dots, Y\_k\\) elegidas para que la transformación sea biyectiva y el jacobiano sencillo; después se integran las auxiliares para obtener la marginal de \\(Y\_1\\).

---

## E.2 La distribución t

Sean \\(Z \sim \mathcal{N}(0,1)\\) y \\(V \sim \chi^2\_\nu\\) independientes, y \\(T = Z/\sqrt{V/\nu}\\). La densidad conjunta de \\((Z, V)\\) es

\\[
f\_{Z,V}(z, v) = \frac{1}{\sqrt{2\pi}}e^{-z^2/2}\cdot\frac{v^{\nu/2 - 1}e^{-v/2}}{2^{\nu/2}\Gamma(\nu/2)}, \qquad z \in \mathbb{R},\ v > 0 .
\\]

Se usa la variable auxiliar \\(W = V\\). La transformación \\((z, v) \mapsto (t, w) = \big(z/\sqrt{v/\nu},\ v\big)\\) es una biyección de \\(D = \mathbb{R} \times (0, \infty)\\) en sí mismo, con inversa

\\[
z = t\sqrt{w/\nu}, \qquad v = w,
\\]

y jacobiano

\\[
J = \det\begin{pmatrix} \partial z/\partial t & \partial z/\partial w \\\\ \partial v/\partial t & \partial v/\partial w \end{pmatrix} = \det\begin{pmatrix} \sqrt{w/\nu} & t/(2\sqrt{\nu w}) \\\\ 0 & 1 \end{pmatrix} = \sqrt{w/\nu} .
\\]

Por el teorema E.1, la densidad conjunta de \\((T, W)\\) es

\\[
f\_{T,W}(t, w) = \frac{1}{\sqrt{2\pi}}\\, e^{-t^2 w/(2\nu)}\\;\frac{w^{\nu/2 - 1}e^{-w/2}}{2^{\nu/2}\Gamma(\nu/2)}\\;\sqrt{\frac{w}{\nu}}, \qquad t \in \mathbb{R},\ w > 0 .
\\]

La marginal de \\(T\\) se obtiene integrando en \\(w\\):

\\[
f\_T(t) = \frac{1}{\sqrt{2\pi\nu}\\;2^{\nu/2}\\,\Gamma(\nu/2)}\int\_0^\infty w^{(\nu+1)/2 - 1}\\, e^{-w(1 + t^2/\nu)/2}\\, dw .
\\]

Esta es exactamente la integral que aparece en la demostración del teorema 2.10, y su evaluación con la función gamma concluye igual:

\\[
f\_T(t) = \frac{\Gamma\big(\frac{\nu+1}{2}\big)}{\sqrt{\nu\pi}\\;\Gamma\big(\frac{\nu}{2}\big)}\left(1 + \frac{t^2}{\nu}\right)^{-(\nu+1)/2} .
\\]

La coincidencia no es casual. Derivar \\(\int \Phi(t\sqrt{v/\nu}) f\_V(v)\\,dv\\) respecto a \\(t\\), como se hizo en la sección 2.2.1, produce el factor \\(\sqrt{v/\nu}\\), que es precisamente el jacobiano de este cálculo.

---

## E.3 La distribución F

Sean \\(U \sim \chi^2\_{\nu\_1}\\) y \\(V \sim \chi^2\_{\nu\_2}\\) independientes, y \\(F = (U/\nu\_1)/(V/\nu\_2)\\). Escríbase \\(a = \nu\_1/2\\), \\(b = \nu\_2/2\\) y \\(c = \nu\_1/\nu\_2\\). La densidad conjunta de \\((U, V)\\) es

\\[
f\_{U,V}(u, v) = \frac{u^{a-1}e^{-u/2}}{2^a\Gamma(a)}\cdot\frac{v^{b-1}e^{-v/2}}{2^b\Gamma(b)}, \qquad u, v > 0 .
\\]

Con la variable auxiliar \\(W = V\\), la transformación \\((u, v) \mapsto (x, w) = \big(u/(cv),\ v\big)\\) es una biyección de \\((0,\infty)^2\\) en sí mismo, con inversa \\(u = cxw\\), \\(v = w\\), y jacobiano

\\[
J = \det\begin{pmatrix} cw & cx \\\\ 0 & 1 \end{pmatrix} = cw .
\\]

La densidad conjunta de \\((F, W)\\) es

\\[
f\_{F,W}(x, w) = \frac{(cxw)^{a-1}e^{-cxw/2}\\; w^{b-1}e^{-w/2}}{2^{a+b}\\,\Gamma(a)\Gamma(b)}\\; cw = \frac{c^a x^{a-1}}{2^{a+b}\\,\Gamma(a)\Gamma(b)}\\; w^{a+b-1}e^{-w(1+cx)/2} .
\\]

Integrando en \\(w\\) con \\(\int\_0^\infty w^{a+b-1}e^{-w(1+cx)/2}\\,dw = \Gamma(a+b)\\,\big(2/(1+cx)\big)^{a+b}\\),

\\[
f\_F(x) = \frac{\Gamma(a+b)}{\Gamma(a)\Gamma(b)}\\; \frac{c^a\\, x^{a-1}}{(1 + cx)^{a+b}}, \qquad x > 0,
\\]

que, con \\(a = \nu\_1/2\\), \\(b = \nu\_2/2\\) y \\(c = \nu\_1/\nu\_2\\), es la densidad dada en la sección 2.2.1. \\(\blacksquare\\)

---

## E.4 Un subproducto: la relación con la distribución beta

El mismo método da con facilidad la relación entre la \\(F\\) y la beta (ejercicio 9 de la Unidad 2). Si \\(U \sim \chi^2\_{\nu\_1}\\) y \\(V \sim \chi^2\_{\nu\_2}\\) son independientes, la transformación \\((u, v) \mapsto (b, s) = \big(u/(u+v),\ u+v\big)\\) tiene inversa \\(u = bs\\), \\(v = (1-b)s\\) y jacobiano \\(s\\). La densidad conjunta de \\((B, S)\\) resulta

\\[
f\_{B,S}(b, s) = \frac{b^{\nu\_1/2 - 1}(1-b)^{\nu\_2/2 - 1}}{B(\nu\_1/2, \nu\_2/2)}\\;\cdot\\;\frac{s^{(\nu\_1+\nu\_2)/2 - 1}e^{-s/2}}{2^{(\nu\_1+\nu\_2)/2}\\,\Gamma\big(\frac{\nu\_1+\nu\_2}{2}\big)},
\\]

que se factoriza. Por tanto \\(B = U/(U+V) \sim \mathrm{Beta}(\nu\_1/2, \nu\_2/2)\\) y \\(S = U + V \sim \chi^2\_{\nu\_1+\nu\_2}\\), y ambas son independientes. Como \\(B = cF/(1 + cF)\\), se obtiene la relación del ejercicio. Este cálculo es un ejemplo de lo que el método de condicionamiento no da directamente: la independencia entre \\(B\\) y \\(S\\) se lee en la factorización de la densidad conjunta.
