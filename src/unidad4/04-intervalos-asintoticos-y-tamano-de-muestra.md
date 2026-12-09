# 4.4 Intervalos asintóticos y tamaño de muestra

Fuera de los modelos normales casi nunca se dispone de un pivote exacto. La normalidad asintótica del estimador de máxima verosimilitud proporciona un método general para construir intervalos aproximados en cualquier modelo regular.

---

## 4.4.1 Intervalos basados en máxima verosimilitud

Bajo las condiciones de regularidad de la sección 3.3, el EMV cumple \\(\sqrt{n}(\hat{\theta}\_n - \theta) \xrightarrow{d} \mathcal{N}(0, 1/I(\theta))\\), es decir,

\\[
\sqrt{n\\,I(\theta)}\\,(\hat{\theta}\_n - \theta) \xrightarrow{d} \mathcal{N}(0,1).
\\]

**Proposición 4.13 (Intervalo de Wald).** Si además \\(I\\) es continua y positiva, el intervalo

\\[
\hat{\theta}\_n \pm \frac{z\_{\alpha/2}}{\sqrt{n\\,I(\hat{\theta}\_n)}}
\\]

tiene probabilidad de cobertura que tiende a \\(1-\alpha\\) cuando \\(n \to \infty\\).

*Demostración.* Como \\(\hat{\theta}\_n\\) es consistente e \\(I\\) es continua, \\(I(\hat{\theta}\_n)/I(\theta) \xrightarrow{P} 1\\) por mapeo continuo. Entonces

\\[
\sqrt{n\\,I(\hat{\theta}\_n)}\\,(\hat{\theta}\_n - \theta) = \sqrt{\frac{I(\hat{\theta}\_n)}{I(\theta)}}\cdot\sqrt{n\\,I(\theta)}\\,(\hat{\theta}\_n - \theta) \xrightarrow{d} \mathcal{N}(0,1)
\\]

por Slutsky, y la probabilidad de que este cociente esté en \\([-z\_{\alpha/2}, z\_{\alpha/2}]\\) tiende a \\(1-\alpha\\). Despejando \\(\theta\\) se obtiene el intervalo. \\(\blacksquare\\)

La cantidad \\(1/\sqrt{n I(\hat{\theta})}\\) es el **error estándar** estimado del EMV. Cuando \\(I\\) es difícil de calcular, se sustituye \\(nI(\hat{\theta})\\) por la **información observada** \\(-\ell''(\hat{\theta})\\), que también es consistente; los programas de ajuste de modelos reportan este error estándar.

**Ejemplo 4.14.** Varios intervalos de este capítulo son casos particulares.

1. *Bernoulli:* \\(\hat{p} = \overline{X}\\) e \\(I(p) = 1/(p(1-p))\\) dan el intervalo de Wald de la sección 4.2.3.
2. *Poisson:* \\(\hat{\lambda} = \overline{X}\\) e \\(I(\lambda) = 1/\lambda\\) dan \\(\overline{X} \pm z\_{\alpha/2}\sqrt{\overline{X}/n}\\).
3. *Exponencial:* \\(\hat{\lambda} = 1/\overline{X}\\) e \\(I(\lambda) = 1/\lambda^2\\) dan \\(\hat{\lambda}\big(1 \pm z\_{\alpha/2}/\sqrt{n}\big)\\). Con los datos del ejemplo 4.3 (\\(n = 10\\), \\(\sum x\_i = 47.3\\)), \\(\hat{\lambda} = 0.211\\) y el intervalo de 95 % es \\([0.080,\ 0.342]\\), frente al exacto \\([0.101,\ 0.361]\\). Con \\(n = 10\\) ambos intervalos difieren apreciablemente: el asintótico es simétrico alrededor de \\(\hat{\lambda}\\) y la distribución de \\(\hat{\lambda}\\) no lo es. La práctica 4.4 del laboratorio compara sus coberturas.

**Intervalos para funciones del parámetro.** Para estimar \\(\tau(\theta)\\) se combinan la invariancia del EMV y el método delta: \\(\tau(\hat{\theta}) \pm z\_{\alpha/2}\\,|\tau'(\hat{\theta})|/\sqrt{nI(\hat{\theta})}\\). Alternativamente, si \\(\tau\\) es monótona, basta aplicar \\(\tau\\) a los extremos de un intervalo para \\(\theta\\); este segundo método respeta el rango del parámetro y suele comportarse mejor. Una variante útil es construir el intervalo en una escala donde la distribución sea más simétrica (por ejemplo, \\(\ln\lambda\\) o el logit de \\(p\\)) y transformar de regreso.

---

## 4.4.2 Determinación del tamaño de muestra

Antes de recolectar datos conviene decidir cuántos se necesitan. Si se quiere que el margen de error de un intervalo de nivel \\(1-\alpha\\) no exceda una cantidad \\(E\\) fijada de antemano, se despeja \\(n\\) de la fórmula del margen.

**Media con \\(\sigma\\) conocida.** De \\(z\_{\alpha/2}\sigma/\sqrt{n} \le E\\):

\\[
n \ge \Big(\frac{z\_{\alpha/2}\\,\sigma}{E}\Big)^2 .
\\]

En la práctica \\(\sigma\\) es desconocida y se usa un valor de un estudio previo, de una muestra piloto o de una estimación grosera. Una regla para variables aproximadamente normales es \\(\sigma \approx \text{rango}/4\\), que se apoya en que \\(\mu \pm 2\sigma\\) contiene cerca del 95 % de la población. Si después se usa el intervalo \\(t\\), el margen logrado puede ser algo mayor que \\(E\\); para muestras pequeñas el cálculo puede iterarse sustituyendo \\(z\_{\alpha/2}\\) por \\(t\_{\alpha/2,n-1}\\).

**Proporción.** De \\(z\_{\alpha/2}\sqrt{p(1-p)/n} \le E\\):

\\[
n \ge \frac{z\_{\alpha/2}^2\\; p(1-p)}{E^2}.
\\]

Si no se tiene información sobre \\(p\\), se usa el máximo de \\(p(1-p)\\), que es \\(1/4\\):

\\[
n \ge \frac{z\_{\alpha/2}^2}{4E^2} .
\\]

**Ejemplo 4.15.** Una encuesta quiere estimar una proporción con margen de error de 3 puntos porcentuales y 95 % de confianza. La fórmula conservadora da \\(n \ge 1.96^2/(4 \cdot 0.03^2) = 1067.1\\), es decir, 1068 personas. Si un estudio previo indica que \\(p\\) está cerca de 0.15, basta \\(n \ge 1.96^2(0.15)(0.85)/0.03^2 = 544.2\\), es decir, 545. Reducir el margen a la mitad multiplica por cuatro el tamaño de muestra.

**Poblaciones finitas.** Si la población tiene \\(N\\) unidades y se muestrea sin reemplazo, la corrección por población finita (sección 2.1.2) reduce el tamaño necesario a

\\[
n = \frac{n\_0}{1 + (n\_0 - 1)/N},
\\]

donde \\(n\_0\\) es el tamaño calculado con las fórmulas anteriores. Para una población de 2000 estudiantes y \\(n\_0 = 1068\\), se obtiene \\(n = 697\\). Los cálculos para diseños estratificados y por conglomerados se estudian en *Teoría del Muestreo*.

La determinación del tamaño de muestra para **pruebas** de hipótesis, que depende también de la potencia deseada, se trata en la sección 5.4.
