# R23-T044: Electrical Conductivity (`electronics/electric_conductivity.py`)

## 1. The Idea
Electrical conductivity ($\sigma$) measures how easily electric charge moves through a material under an applied electric field. It depends on three factors:

- **Carrier number density ($n$):** How many mobile charge carriers exist per unit volume ($\text{m}^{-3}$).
- **Carrier charge ($q$):** The charge magnitude of each carrier ($\text{C}$).
- **Carrier mobility ($\mu$):** How fast carriers drift per unit electric field ($\text{m}^2/(\text{V}\cdot\text{s})$).

Combining these gives:

$$\sigma = n \cdot q \cdot \mu$$

## 2. Hand-Worked Example
Suppose a material has:
- $n = 1.0 \times 10^{20}\ \text{m}^{-3}$
- $q = 1.6021 \times 10^{-19}\ \text{C}$
- $\mu = 0.1\ \text{m}^2/(\text{V}\cdot\text{s})$

Multiply them step by step:

1. $n \cdot q = (1.0 \times 10^{20}) \times (1.6021 \times 10^{-19}) = 16.021\ \text{C}/\text{m}^3$
2. $\sigma = (n \cdot q) \cdot \mu = 16.021 \times 0.1 = 1.6021\ \text{S/m}$

To isolate another variable when given $\sigma$ and two other inputs:
- Solve for $n$: $n = \frac{\sigma}{q \cdot \mu}$
- Solve for $q$: $q = \frac{\sigma}{n \cdot \mu}$
- Solve for $\mu$: $\mu = \frac{\sigma}{n \cdot q}$

## 3. Diagram
```text
[Carrier Density n] --\
[Carrier Charge q]  ---+--> ( n * q * mu ) --> [Conductivity sigma]
[Carrier Mobility mu] -/

Rearranged solve-for branches:
  sigma / (q * mu) --> n
  sigma / (n * mu) --> q
  sigma / (n * q)  --> mu
