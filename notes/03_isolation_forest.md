# Isolation Forest (Liu, Ting and Zhou, 2008)

## Idea
Unusual points are few and different, so random splits separate them quickly.

## How it works
1. Take a random subsample of the data.
2. Pick a random feature and a random split value between its minimum and maximum.
3. Repeat until points are isolated or a height limit is reached.
4. Build many such trees.

## Anomaly score
For a point x among n samples, with E(h(x)) the average path length over all trees:

```math
s(x, n) = 2^{-\frac{E(h(x))}{c(n)}}
```

c(n) is the average path length of an unsuccessful search in a binary search tree:

```math
c(n) = 2H(n-1) - \frac{2(n-1)}{n}, \qquad H(i) \approx \ln i + 0.5772
```

- s close to 1: anomaly
- s well below 0.5: normal
- all points near 0.5: no clear anomalies

## In my code
scikit-learn's `score_samples` returns the negative of s, so lower means more unusual. I use 300 trees.
