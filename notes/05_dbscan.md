# DBSCAN (Ester et al., 1996)

## Idea
Clusters are dense regions separated by sparse ones. Points in sparse regions are noise.

## Definitions
The neighbourhood of p within radius eps, in data set D:

```math
N_{\varepsilon}(p) = \lbrace q \in D \mid \text{dist}(p, q) \le \varepsilon \rbrace
```

p is a **core point** if:

```math
|N_{\varepsilon}(p)| \ge \text{MinPts}
```

- **Border point:** not a core point, but inside the neighbourhood of one.
- **Noise point:** neither. These are the outliers.
- **Density-reachable:** connected to a core point through a chain of core points, each within eps of the next.

## Choosing eps
Plot each point's distance to its k-th nearest neighbour in sorted order, and take eps at the elbow of the curve. The paper suggests k = 4 for two-dimensional data.

## Limitations
- Results depend on eps and MinPts.
- One eps struggles when clusters have very different densities.
- It gives labels, not a ranking.
