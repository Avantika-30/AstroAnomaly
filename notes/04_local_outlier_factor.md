# Local Outlier Factor (Breunig et al., 2000)

## Idea
A point is an outlier if it sits in a much sparser region than its neighbours do.

## Definitions
k-distance(o) is the distance from o to its k-th nearest neighbour. N_k(p) is the set of nearest neighbours of p.

Reachability distance:

```math
\text{reach-dist}_k(p, o) = \max\lbrace k\text{-distance}(o),\ d(p, o) \rbrace
```

Local reachability density:

```math
\text{lrd}_k(p) = \left( \frac{1}{|N_k(p)|} \sum_{o \in N_k(p)} \text{reach-dist}_k(p, o) \right)^{-1}
```

Local outlier factor:

```math
\text{LOF}_k(p) = \frac{1}{|N_k(p)|} \sum_{o \in N_k(p)} \frac{\text{lrd}_k(o)}{\text{lrd}_k(p)}
```

## Reading the value
- About 1: as dense as its neighbours
- Much greater than 1: outlier
- Below 1: denser than its neighbours

## In my code
`negative_outlier_factor_` is minus LOF, so more negative means more unusual. I use 35 neighbours.
