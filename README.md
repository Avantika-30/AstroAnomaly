AstroAnomaly

Can a computer spot a strange star without being told what strange looks like?

AstroAnomaly ranks stars in NASA Kepler data by how unusual their light curves look, using unsupervised machine learning, and tests honestly whether that works. It is my BYOP project for 2026-27.

Anything the method flags is a candidate to look at, not a discovery. A strange light curve could be something new, a rare known star type, or an instrument fault.

Motivation:

Volunteers once noticed KIC 8462852 (Boyajian's Star) dimming in deep, irregular dips that no known object explained (Boyajian et al., 2016). Telescopes collect far more data than anyone can inspect by hand, and a classifier trained on known star types can only find known types. This project asks whether a program can point out the strangest stars first.

It follows the approach of Giles and Walkowicz (2019). My contribution is a small, carefully tested version that I understand fully.

Method:
1) Download Kepler long-cadence light curves with Lightkurve.
2) Clean each light curve (remove NaNs, normalise by the median).
3) Turn each one into a few features: how much it varies, how lopsided it is, how large the swings are, and how many dips it has.
4) Scale the features to the same range.
5) Rank the stars with three anomaly detectors: Isolation Forest, Local Outlier Factor (LOF) and DBSCAN     (scikit-learn).
6) Compare the three rankings and run the tests below.
7) Inspect the top-ranked stars by eye.

How it will be tested :-
Boyajian's Star test: does each method rank KIC 8462852 highly in Quarter 8 (when it dips) and not in Quarter 4 (when it is quiet)?
Injection test: add artificial dips of different depths to ordinary stars and measure how deep a dip must be before each method notices it.
Method comparison: how much do the three top lists overlap, and where do they disagree?

Failures will be reported as well as successes.


Ideas for later:

Only after the core tests are done. These are possible extensions, not promises.

1) Explain why a star was flagged. The detectors give a ranking, not a reason. Two ways to add one:
Feature z-scores or percentiles: for each flagged star, show which features are most extreme compared with typical stars (for example, "dip count in the top 1%"). Simple to do and easy to read next to each light curve.
SHAP: score how much each feature pushed a star's anomaly score up.
Either way, this only says which features stood out. Deciding what the star actually is (real behaviour, instrument glitch, or unclear) still needs inspecting the light curve by eye.

2) Autoencoder anomaly score.

3) A simple candidate viewer page.




Author:
Avantika Mall, first-year BSMS Physics. GitHub: Avantika-30