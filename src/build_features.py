"""Build the feature table for a random sample of Kepler stars.

Run from the project folder:   python src/build_features.py --n 1000
Safe to stop (Ctrl+C) and run again: it resumes where it left off.
"""
import argparse
import os
import time
import warnings

import numpy as np
import pandas as pd
import lightkurve as lk
from scipy import stats
from astroquery.ipac.nexsci.nasa_exoplanet_archive import NasaExoplanetArchive

warnings.filterwarnings("ignore")

BOYAJIAN = 8462852
QUARTERS = (4, 8)
SEED = 42
KEPMAG_MAX = 15

CANDIDATES = "data/candidates.csv"   # all candidate stars, shuffled once
TRIED = "data/tried.txt"             # stars already attempted (kept or rejected)
OUT = "results/features.csv"         # one row per star per quarter


def get_lc(kic, quarter):
    result = lk.search_lightcurve(
        f"KIC {kic}", mission="Kepler", author="Kepler", cadence="long", quarter=quarter
    )
    if len(result) == 0:
        return None
    return result[0].download().remove_nans().normalize()


def basic_features(lc):
    flux = np.asarray(lc.flux.value, dtype=float)
    return {
        "std": np.std(flux),
        "amplitude": np.percentile(flux, 99) - np.percentile(flux, 1),
        "skewness": stats.skew(flux),
        "kurtosis": stats.kurtosis(flux),
        "min_flux": np.min(flux),
    }


def load_candidates():
    if os.path.exists(CANDIDATES):
        return pd.read_csv(CANDIDATES)["kepid"].tolist()
    table = NasaExoplanetArchive.query_criteria(table="keplerstellar", select="kepid,kepmag")
    df = table.to_pandas().drop_duplicates(subset="kepid")
    df = df[df["kepmag"] < KEPMAG_MAX]
    ids = np.random.default_rng(SEED).permutation(df["kepid"].to_numpy())
    ids = [int(k) for k in ids if int(k) != BOYAJIAN]
    ids = [BOYAJIAN] + ids                      # Boyajian's Star always goes first
    pd.Series(ids, name="kepid").to_csv(CANDIDATES, index=False)
    return ids


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--n", type=int, default=1000, help="number of stars to keep")
    args = parser.parse_args()

    os.makedirs("data", exist_ok=True)
    os.makedirs("results", exist_ok=True)

    print("Loading the candidate star list (the first run can take several minutes)...")
    candidates = load_candidates()

    tried = set()
    if os.path.exists(TRIED):
        tried = {int(x) for x in open(TRIED).read().split()}
    kept = 0
    if os.path.exists(OUT):
        kept = pd.read_csv(OUT)["kic"].nunique()
    print(f"Resuming: {len(tried)} stars tried, {kept} kept")

    start = time.time()
    for kic in candidates:
        if kept >= args.n:
            break
        if kic in tried:
            continue
        rows = []
        try:
            for q in QUARTERS:
                lc = get_lc(kic, q)
                if lc is None:
                    raise ValueError(f"no data in Q{q}")
                row = basic_features(lc)
                row.update(kic=kic, quarter=q)
                rows.append(row)
        except Exception as e:
            print(f"rejected {kic}: {e}")
            rows = []
        with open(TRIED, "a") as f:
            f.write(f"{kic}\n")
        if rows:
            pd.DataFrame(rows).to_csv(OUT, mode="a", header=not os.path.exists(OUT), index=False)
            kept += 1
            minutes = (time.time() - start) / 60
            print(f"kept {kic}  ({kept} of {args.n}, {minutes:.1f} min this session)")

    print(f"Done: {kept} stars in {OUT}")


if __name__ == "__main__":
    main()