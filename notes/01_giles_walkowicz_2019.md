# Systematic Serendipity (Giles and Walkowicz, 2019)

Paper: https://arxiv.org/abs/1812.07156

## Question
Can unsupervised machine learning find unusual stars in Kepler data without being told what to look for?

## Data
- Kepler long-cadence light curves (Data Release 25), quarters 4, 8, 11 and 16.
- 149,789 objects present in all four quarters.
- Boyajian's Star is quiet in Q4 and Q11, and dips in Q8 and Q16.

## Method
1. Describe each light curve with 60 features.
2. Standardise each feature to zero mean and unit variance:

```math
z = \frac{x - \mu}{\sigma}
```

3. Cluster with DBSCAN. Stars that belong to no cluster are outliers.
4. The minimum number of points is scaled from a small sample to the full data set:

```math
k = 4 \times \frac{N_{\text{total}}}{N_{\text{sample}}}
```

The radius (eps) is read from the elbow of the k-distance curve.

## Results

| Quarter | Stars flagged as outliers |
| --- | --- |
| Q4 | 3.25% |
| Q8 | 3.37% |
| Q11 | 3.92% |
| Q16 | 3.84% |

Boyajian's Star is a normal cluster member in Q4 and Q11 and an outlier in Q8 and Q16.

## Limitations
- The choice of eps is partly subjective.
- Stars at the sparse edges of clusters are often flagged.
- The method does not say why a star is unusual.
- Boyajian's Star is the only benchmark.

## How this relates to my project
I use 5 features instead of 60, add Isolation Forest and LOF, and add an injection test.
