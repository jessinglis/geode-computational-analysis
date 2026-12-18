# geode-computational-analysis

A personal learning project where I analyse behavioural data from the GEODE perceptual decision making task

It is a set of Python scripts that reproduce key figures from Chakravarty et al. (2026)

I built these scripts in November 2026 with the purpose of consolidating what I learned during the SURFiN computational neuroscience bootcamp on my research placement at the Pagan Lab, University of Edinburgh.


## What is GEODE?

GEODE (Gathering Evidence to Optimize Decisions) is an online video game designed to measure perceptual integration. Participants see brief light flashes on the left and right sides of the screen, across 10 time bins per trial, and judge which side had more flashes. They learn from feedback over 200 trials (Chakravarty et al., 2026)

The dataset is publicly available from 
https://doi.org/10.5281/zenodo.16998131


## What follows in this repo

| File | What it does |
|------|--------------|
| 'fig2_behavioural_overview.py' | Rolling accuracy and psychometric curves |
| 'fig3_temporal_weighting.py' | Per bin, logistic regression for temporal evidence weighting |
| 'fig4_sdt_model.py' | Signal detection theory model fitting with maximum likelihood estimation |


## What I've learned 

- Data wrangling with pandas (groupby, filtering, rolling windows)
- Psychometric curve fitting
- Logistic regression with statsmodels
- Signal detection theory, computational model fitting
- Maximum likelihood estimation with scipy.optimize
- Numerical methods for standard error estimation (Hessian)

## Tools used

Python, pandas, numpy, matplotlib, scipy, statsmodels