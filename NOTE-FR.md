# Pourquoi 907 est le plus petit contre-exemple

**Yenalda, avec l’assistance de Codex (OpenAI)** · 28 novembre 2026

Écris les nombres de Fibonacci modulo $q$, comme si tu ne gardais que le reste de chaque division par $q$. Dès que deux restes successifs redeviennent 0 puis 1, toute la suite repart à l’identique. Le temps qu’il faut pour retrouver ce couple est la **période** $\pi(q)$. Le **rang** $z(p)$ répond à une autre question. À quel premier indice positif un nombre de Fibonacci est-il divisible par $p$ ?

Goel se demande si on peut trouver un premier $p=kq+1$, avec $k\ge4$, dont le rang divise la période modulo $q$. Baris a déjà montré que oui avec $q=2837$. On démontre que **le plus petit $q$ est 907** et qu’à cette valeur, **un seul premier $p$ convient**. Ce $p$ a 90 chiffres et son rang vaut 1816, exactement la période modulo 907. [Question OQ2](https://arxiv.org/html/2604.17847v3#S10) · [Baris](https://x.com/b9r7s)

L’idée qui rend la preuve exhaustive tient dans la récurrence. Si $z(p)=d$, les nombres de Fibonacci divisibles par $p$ tombent exactement aux indices multiples de $d$. Ainsi, pour un $q$ fixé, tout premier $p$ qui convient doit diviser le nombre entier $F_{\pi(q)}$. On peut donc dresser une liste finie même si $p$ est immense. Le programme calcule toutes les périodes nécessaires jusqu’à 907, vérifie les décompositions en facteurs premiers en refaisant les multiplications, puis filtre les facteurs qui laissent un reste de 1 modulo $q$. La primalité des facteurs est prouvée par PARI/GP, avec un certificat supplémentaire pour le nombre à 90 chiffres. [Preuve et programme](README.md)

Il y a aussi une conséquence sur l’indicatrice d’Euler $\varphi$, qui compte les entiers premiers avec un nombre donné. Si un nombre est divisible par le premier $p$, son indicatrice est divisible par $p-1$. Ici $p-1$ est divisible par 907. Pour **chaque** multiple positif $m$ de 1816, on obtient donc $907\mid\varphi(F_m)$. Or $2\cdot907+1=1815$ est composé. Cela fournit un cas que l’article disait absent jusqu’à 50 000. [Calculs de l’article](https://arxiv.org/html/2604.17847v3#S8)
