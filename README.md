# Cosmic Expansion History and the Evolution of Dark Energy

<p align="center">
  <strong>Computational Cosmology | Dark Energy | ΛCDM | CPL Cosmology | MCMC Parameter Estimation</strong>
</p>

<p align="center">
  <img src="dark_energy_history.png" alt="Cosmological parameter constraints and dark energy evolution" width="100%">
</p>

## Overview

The accelerating expansion of the Universe is one of the most important open problems in modern cosmology. Understanding the physical nature of dark energy requires investigating the relationship between cosmic expansion, cosmological parameters, and the evolution of the dark energy equation of state.

This project develops a computational cosmology framework to investigate the expansion history of the Universe and constrain evolving dark energy using two cosmological models: the standard Lambda Cold Dark Matter (ΛCDM) model and the Chevallier–Polarski–Linder (CPL) parameterization.

The implementation combines simulated Type Ia supernova distance measurements and baryon acoustic oscillation (BAO) observables to estimate cosmological parameters through numerical optimization and Markov Chain Monte Carlo (MCMC) sampling.

The framework also reconstructs the redshift-dependent dark energy equation of state and explores correlations between cosmological parameters.

## Research Objectives

- Investigate the expansion history of the Universe.
- Model the evolution of dark energy with cosmological redshift.
- Compare ΛCDM and evolving dark energy cosmologies.
- Simulate Type Ia supernova distance measurements.
- Model BAO distance observables.
- Perform joint cosmological parameter estimation.
- Investigate parameter uncertainties and degeneracies through MCMC sampling.
- Reconstruct the dark energy equation of state across cosmic redshift.

## 1. Cosmological Models

### 1.1 ΛCDM Cosmology

The ΛCDM model represents dark energy as a cosmological constant with a constant equation-of-state parameter:

\[
w(z)=-1
\]

For a spatially flat Universe containing matter and a cosmological constant, the normalized Hubble expansion rate is:

\[
E(z)=\frac{H(z)}{H_0}
\]

\[
E(z)=
\sqrt{\Omega_m(1+z)^3+(1-\Omega_m)}
\]

where:

- \(H(z)\): Hubble expansion rate at redshift \(z\).
- \(H_0\): Present-day Hubble constant.
- \(\Omega_m\): Present-day matter density parameter.

### 1.2 CPL Evolving Dark Energy Model

The Chevallier–Polarski–Linder parameterization describes a time-dependent dark energy equation of state:

\[
w(z)=w_0+w_a\frac{z}{1+z}
\]

where:

- \(w_0\): Present-day dark energy equation-of-state parameter.
- \(w_a\): Dark energy evolution parameter.
- \(z\): Cosmological redshift.

The normalized expansion rate is:

\[
E(z)=
\sqrt{
\Omega_m(1+z)^3+
(1-\Omega_m)f(z)
}
\]

with:

\[
f(z)=
(1+z)^{3(1+w_0+w_a)}
\exp\left(-\frac{3w_a z}{1+z}\right)
\]

This parameterization allows investigation of departures from a constant cosmological-constant equation of state.

## 2. Synthetic Observational Dataset

The framework generates reproducible mock observational datasets using a fixed random seed.

### 2.1 Type Ia Supernovae

The simulated supernova dataset contains:

| Parameter | Configuration |
|---|---:|
| Number of redshift bins | 40 |
| Redshift range | 0.03–1.5 |
| Assumed magnitude uncertainty | 0.02 mag |
| Random seed | 17 |

The distance-modulus prediction is:

\[
\mu(z)=5\log_{10}
\left[(1+z)\chi(z)\right]
\]

where the dimensionless comoving distance is:

\[
\chi(z)=\int_0^z\frac{dz'}{E(z')}
\]

The additive supernova magnitude offset is treated as a nuisance parameter and removed by centering the residuals.

### 2.2 Baryon Acoustic Oscillations

The simulated BAO dataset uses six redshift points:

\[
z_{\mathrm{BAO}}=
[0.30,0.50,0.70,0.93,1.32,2.33]
\]

Two distance observables are implemented.

**Transverse comoving distance:**

\[
\frac{D_M(z)}{r_d}
=
\frac{c}{100hr_d}\chi(z)
\]

**Hubble distance:**

\[
\frac{D_H(z)}{r_d}
=
\frac{c}{100hr_dE(z)}
\]

where:

- \(D_M\): Transverse comoving distance.
- \(D_H\): Hubble distance.
- \(r_d\): Sound horizon at the baryon drag epoch.
- \(h\): Dimensionless Hubble constant.
- \(c\): Speed of light.

The assumed fractional BAO uncertainty is 1.2%.

**Important:** These are synthetic observations generated from specified input cosmological parameters, not measurements downloaded from Pantheon+, DESI, or another observational survey.

## 3. Cosmological Parameter Estimation

The framework estimates four cosmological parameters:

| Parameter | Physical meaning | Input value |
|---|---|---:|
| \(\Omega_m\) | Matter density parameter | 0.31 |
| \(hr_d\) | Hubble parameter × sound horizon (Mpc) | 100.0 |
| \(w_0\) | Present-day dark energy equation of state | -0.75 |
| \(w_a\) | Dark energy evolution parameter | -0.80 |

An external Gaussian prior is imposed on the matter density:

\[
\Omega_m=0.31\pm0.02
\]

### 3.1 Chi-square Optimization

The joint objective function combines supernova, BAO, and matter-density prior contributions:

\[
\chi^2=
\chi^2_{\mathrm{SN}}+
\chi^2_{\mathrm{BAO}}+
\chi^2_{\mathrm{prior}}
\]

The supernova contribution is:

\[
\chi^2_{\mathrm{SN}}
=
\sum_i
\left(\frac{\Delta\mu_i}{\sigma_{\mathrm{SN}}}\right)^2
\]

The BAO contribution is:

\[
\chi^2_{\mathrm{BAO}}
=
\sum_j
\left(
\frac{O_j^{\mathrm{obs}}-O_j^{\mathrm{model}}}
{0.012O_j^{\mathrm{model}}}
\right)^2
\]

The matter-density prior is:

\[
\chi^2_{\mathrm{prior}}
=
\left(\frac{\Omega_m-0.31}{0.02}\right)^2
\]

The Nelder–Mead optimization algorithm from SciPy is used to minimize the objective function.

Two models are compared:

- ΛCDM: \(w_0=-1,\ w_a=0\).
- CPL: \(w_0\) and \(w_a\) are free parameters.

### 3.2 Markov Chain Monte Carlo

A random-walk Metropolis MCMC sampler explores the CPL cosmological parameter space.

Sampling configuration:

| Setting | Value |
|---|---:|
| Total iterations | 60,000 |
| Burn-in | 5,000 |
| Retained iterations | 55,000 |
| Sampling method | Metropolis |
| Proposal distribution | Gaussian |
| Credible interval | 16th–84th percentiles |

The Metropolis acceptance probability is:

\[
P_{\mathrm{accept}}
=
\min\left(1,
\exp\left[-\frac{\chi^2_{\mathrm{new}}-\chi^2_{\mathrm{old}}}{2}\right]
\right)
\]

Posterior medians and asymmetric uncertainty intervals are calculated for all four cosmological parameters.

## 4. Computational Results

### 4.1 Cosmological Model Comparison

The optimization produces the following minimum chi-square values:

| Cosmological model | Minimum chi-square |
|---|---:|
| ΛCDM | 88.1 |
| CPL \(w_0w_a\)CDM | 62.5 |

\[
\Delta\chi^2=25.6
\]

The CPL model produces a lower minimum chi-square on the simulated dataset, despite having two additional free parameters.

This result demonstrates the fitting behaviour of the implemented models on the generated dataset. It is not observational evidence that dark energy evolves.

### 4.2 Recovered Cosmological Parameters

| Parameter | Input | Recovered median | 16th–84th percentile |
|---|---:|---:|---:|
| \(\Omega_m\) | 0.310 | 0.304 | 0.292–0.316 |
| \(hr_d\) (Mpc) | 100.00 | 100.570 | 99.837–101.306 |
| \(w_0\) | -0.750 | -0.726 | -0.789–-0.660 |
| \(w_a\) | -0.800 | -0.843 | -1.207–-0.500 |

The recovered posterior estimates are consistent with the specified input parameters within the reported uncertainty intervals.

The results demonstrate parameter recovery and uncertainty estimation within the simulated cosmological framework.

## 5. Dark Energy Evolution Reconstruction

The redshift-dependent dark energy equation of state is reconstructed using:

\[
w(z)=w_0+w_a\frac{z}{1+z}
\]

The reconstruction covers:

\[
0\leq z\leq2.5
\]

Posterior samples are propagated into the reconstructed equation-of-state history.

The resulting visualization includes:

- Input CPL evolution curve.
- 16th–84th percentile uncertainty region.
- Cosmological-constant reference line at \(w(z)=-1\).
- Redshift-dependent evolution of dark energy.

This analysis illustrates how uncertainties in \(w_0\) and \(w_a\) propagate into the reconstructed dark energy history.

## 6. Results Visualization

### Cosmological Parameter Constraints and Dark Energy Evolution

![Cosmic expansion history and dark energy evolution](dark_energy_history.png)

**Left panel – Cosmological parameter constraints**

The two-dimensional histogram illustrates the MCMC posterior distribution in the \(w_0-w_a\) parameter plane.

It includes:

- Posterior density distribution.
- Original input parameter reference.
- Cosmological-constant reference point.
- Correlation and degeneracy between dark energy parameters.

**Right panel – Dark energy equation-of-state reconstruction**

The reconstruction illustrates:

- Input CPL equation-of-state evolution.
- Posterior 16th–84th percentile uncertainty region.
- Cosmological-constant reference at \(w=-1\).
- Redshift dependence across the investigated interval.

## 7. Computational Methodology

The implementation follows this workflow:

1. Define cosmological redshift grids and input parameters.
2. Implement the normalized Hubble expansion function.
3. Calculate dimensionless comoving distances through numerical integration.
4. Generate synthetic Type Ia supernova and BAO datasets.
5. Construct the joint chi-square objective.
6. Optimize ΛCDM and CPL model parameters.
7. Execute Metropolis MCMC sampling.
8. Calculate posterior parameter distributions.
9. Reconstruct the dark energy equation of state.
10. Generate parameter-space and redshift-evolution visualizations.

## 8. Technology Stack

| Technology | Application |
|---|---|
| Python | Computational cosmology |
| NumPy | Numerical calculations and synthetic data generation |
| SciPy | Nonlinear parameter optimization |
| Matplotlib | Scientific visualization |

## 9. Installation and Execution

### Requirements

```bash
pip install numpy scipy matplotlib
```

### Execute the simulation

```bash
python main.py
```

The program performs:

- Synthetic observational data generation.
- ΛCDM and CPL model fitting.
- Chi-square comparison.
- MCMC parameter sampling.
- Cosmological parameter estimation.
- Dark energy history reconstruction.
- Scientific visualization.

### Generated output

```text
dark_energy_history.png
```

## 10. Project Structure

```text
Cosmic-Expansion-History-and-the-Evolution-of-Dark-Energy/
│
├── main.py
├── dark_energy_history.png
└── README.md
```

## 11. Model Assumptions and Limitations

- Assumes a spatially flat cosmological background.
- Does not explicitly include radiation or neutrino contributions.
- Uses predefined input cosmological parameters to generate synthetic observations.
- Assumes independent, uniform supernova magnitude errors.
- Uses a fixed fractional BAO uncertainty.
- Includes an external Gaussian prior on the matter density.
- Uses a basic random-walk Metropolis sampler.
- Does not include observational survey covariance matrices or systematic-error modelling.
- Does not include independent MCMC convergence diagnostics.
- Reported constraints represent recovery of simulated input parameters, not observational measurements.

## 12. Future Research Directions

Potential extensions include:

- Incorporating real Pantheon+ Type Ia supernova observations.
- Integrating public DESI BAO measurements.
- Including cosmic microwave background constraints.
- Implementing full observational covariance matrices.
- Performing Bayesian evidence-based model comparison.
- Investigating alternative dark energy parameterizations.
- Exploring non-flat cosmological models.
- Improving MCMC sampling and convergence diagnostics.
- Investigating non-parametric reconstruction of dark energy.
- Studying possible departures from the cosmological constant.

## Research Significance

This project connects theoretical cosmology, numerical modelling, statistical inference, and scientific visualization to investigate the expansion history of the Universe.

By implementing ΛCDM and CPL cosmologies within a unified computational framework, it demonstrates how synthetic distance observations can be used to recover cosmological parameters and investigate the possible evolution of dark energy.

## Author

**Srikanth Shanmugam**

Computational Astrophysics | Cosmology | Theoretical Physics | Scientific Computing

GitHub: https://github.com/srikth

Portfolio: https://srikth.github.io

---

**Project status:** Completed computational implementation with numerical optimization, MCMC parameter estimation, and generated cosmological visualizations.

**Scientific note:** Results are based on synthetic observations and the assumptions of the implemented model. They should not be interpreted as constraints derived from real astronomical surveys.
