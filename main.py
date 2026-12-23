
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import minimize

rng = np.random.default_rng(17)
C = 299792.458                                   # km/s
Z = np.linspace(0, 2.5, 600)
Z_SN = np.linspace(0.03, 1.5, 40)                # binned supernovae
Z_BAO = np.array([0.3, 0.5, 0.7, 0.93, 1.32, 2.33])
SN_ERR = 0.02                                    # mag per bin
BAO_FRAC = 0.012                                 # fractional BAO error
TRUE = np.array([0.31, 100.0, -0.75, -0.8])      # Om, h*r_d (Mpc), w0, wa


def e_of_z(z, om, w0, wa):
    rho_de = (1 + z)**(3 * (1 + w0 + wa)) * np.exp(-3 * wa * z / (1 + z))
    return np.sqrt(om * (1 + z)**3 + (1 - om) * rho_de)


def predict(theta):
    om, hrd, w0, wa = theta
    inv = 1 / e_of_z(Z, om, w0, wa)
    chi = np.r_[0, np.cumsum((inv[1:] + inv[:-1]) / 2 * np.diff(Z))]  # comoving
    mu = 5 * np.log10((1 + Z_SN) * np.interp(Z_SN, Z, chi))   # offset is free
    unit = C / (100 * hrd)
    bao = np.r_[np.interp(Z_BAO, Z, chi), 1 / e_of_z(Z_BAO, om, w0, wa)] * unit
    return mu, bao                                  # D_M/r_d then D_H/r_d


mu_true, bao_true = predict(TRUE)
MU = mu_true + rng.normal(0, SN_ERR, Z_SN.size)
BAO = bao_true * (1 + rng.normal(0, BAO_FRAC, bao_true.size))


def chi2(theta):
    om, hrd, w0, wa = theta
    if not (0.1 < om < 0.6 and 60 < hrd < 140 and -2 < w0 < 0 and -3 < wa < 2
            and w0 + wa < 0):
        return 1e10
    mu, bao = predict(theta)
    d = MU - mu
    d -= d.mean()                                   # marginalise SN magnitude
    return (np.sum((d / SN_ERR)**2)
            + np.sum(((BAO - bao) / (BAO_FRAC * BAO))**2)
            + ((om - 0.31) / 0.02)**2)              # external prior on Om


def main():
    opts = dict(method="Nelder-Mead", options={"maxiter": 4000, "xatol": 1e-6})
    lcdm = minimize(lambda p: chi2([*p, -1, 0]), [0.3, 100], **opts)
    cpl = minimize(chi2, [0.3, 100, -1, 0], **opts)
    print(f"Best chi2: LambdaCDM {lcdm.fun:.1f}, w0waCDM {cpl.fun:.1f}, "
          f"difference {lcdm.fun - cpl.fun:.1f} for 2 extra parameters")

    step = np.array([0.008, 0.6, 0.04, 0.18])
    theta, x2 = cpl.x, cpl.fun
    chain = []
    for _ in range(60000):
        new = theta + rng.normal(0, step)
        x2_new = chi2(new)
        if np.log(rng.random()) < (x2 - x2_new) / 2:
            theta, x2 = new, x2_new
        chain.append(theta)
    s = np.array(chain[5000:])
    for i, name in enumerate(("Omega_m", "h*r_d (Mpc)", "w0", "wa")):
        lo, med, hi = np.percentile(s[:, i], [16, 50, 84])
        print(f"{name:12s} true {TRUE[i]:7.2f}   {med:7.3f} (+{hi - med:.3f} / -{med - lo:.3f})")

    z = np.linspace(0, 2.5, 100)
    w = s[::50, 2, None] + s[::50, 3, None] * z / (1 + z)
    fig, ax = plt.subplots(1, 2, figsize=(13, 5))
    ax[0].hist2d(s[:, 2], s[:, 3], bins=60)
    ax[0].plot(-1, 0, "w*", ms=12, label="Lambda")
    ax[0].plot(*TRUE[2:], "r+", ms=12, label="input")
    ax[0].set(xlabel="w0", ylabel="wa")
    ax[0].legend()
    ax[1].fill_between(z, *np.percentile(w, [16, 84], axis=0), alpha=0.4)
    ax[1].plot(z, TRUE[2] + TRUE[3] * z / (1 + z), label="input")
    ax[1].axhline(-1, ls="--", color="k", label="Lambda")
    ax[1].set(xlabel="Redshift", ylabel="w(z)", ylim=(-2.5, 0))
    ax[1].legend()
    fig.tight_layout()
    fig.savefig("dark_energy_history.png", dpi=150)
    plt.show()


if __name__ == "__main__":
    main()
