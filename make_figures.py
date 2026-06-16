#!/usr/bin/env python3
"""
make_figures.py
===============
Generate the figures for the Decollapse paper.
Outputs PNGs into ../figures/. Run after verify_decollapse.py.
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

beta  = 2/3
astar = np.sqrt(2)/(6*np.pi)
sin2  = 1/3
OUT = "../figures/"

# ----------------------------------------------------------------------
# Figure 1: the three inheritance readings and the resulting parent mass
# ----------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(7.0, 4.3))
readings = [
    ("Boundary\n$p=1$",            1.0,        3e22,  "#999999"),
    ("Naive bulk\n$p=3/2$",  3/2,        143,   "#c44"),
    ("Conformal\n$p=(d{+}1)/d=4/3$", 4/3,      1.7e7, "#2a7"),
]
xs = np.arange(len(readings))
masses = [r[2] for r in readings]
colors = [r[3] for r in readings]
bars = ax.bar(xs, np.log10(masses), color=colors, edgecolor="k", width=0.6)
ax.set_xticks(xs)
ax.set_xticklabels([r[0] for r in readings], fontsize=9)
ax.set_ylabel(r"$\log_{10}(M_{\rm parent}/M_\odot)$")
ax.set_title("Parent mass under the three inheritance readings")
for i, m in enumerate(masses):
    ax.text(i, np.log10(m)+0.4, f"{m:.0e}".replace("e+0","e"),
            ha="center", fontsize=9)
ax.axhline(np.log10(1.7e7), ls=":", c="#2a7", lw=1)
ax.text(2.0, np.log10(1.7e7)-2.3, "LISA band\n1.9 mHz", color="#2a7",
        ha="center", fontsize=8)
ax.text(1.0, np.log10(143)+1.6, "LIGO band\n226 Hz\n(excluded)", color="#c44",
        ha="center", fontsize=8)
ax.set_ylim(0, 24)
plt.tight_layout()
plt.savefig(OUT+"fig1_inheritance.png", dpi=150)
plt.close()
print("fig1_inheritance.png written")

# ----------------------------------------------------------------------
# Figure 2: closed avenues — energy budget impossibility
# ----------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(7.0, 4.0))
Mvals = np.logspace(1, 8, 200)            # Msun
Msun=1.989e30; c=2.998e8; Mpl_kg=2.176e-8; kTc=4.4e6*1.602e-19
Ntot = 4*np.pi*(Mvals*Msun/Mpl_kg)**2
dE   = kTc*Ntot
Mc2  = Mvals*Msun*c**2
ax.loglog(Mvals, dE,  label=r"$\Delta E_{\rm heat}=k_BT_c N_{\rm tot}$", lw=2, c="#c44")
ax.loglog(Mvals, Mc2, label=r"$Mc^2$ (energy budget ceiling)", lw=2, c="#27a")
ax.fill_between(Mvals, Mc2, dE, where=(dE>Mc2), alpha=0.15, color="red")
ax.axvline(1.7e7, ls=":", c="#2a7"); ax.axvline(143, ls=":", c="#999")
ax.set_xlabel(r"$M_{\rm parent}\ [M_\odot]$")
ax.set_ylabel("Energy [J]")
ax.set_title("Heating is impossible: required energy exceeds $Mc^2$")
ax.legend(fontsize=9, loc="upper left")
ax.text(1.7e7, 1e60, "SMBH\n(p=4/3)", fontsize=7, ha="center", color="#2a7")
plt.tight_layout()
plt.savefig(OUT+"fig2_energy_budget.png", dpi=150)
plt.close()
print("fig2_energy_budget.png written")

# ----------------------------------------------------------------------
# Figure 3: beam-splitter attenuation — the freezing factor
# ----------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(7.0, 4.0))
n = np.arange(0, 261)
atten = sin2**n               # intensity attenuation per layer
ax.semilogy(n, atten, lw=2, c="#724")
ax.axhline(1e-122, ls=":", c="#2a7")
ax.axvline(256, ls=":", c="#2a7")
ax.text(120, 1e-120, r"$\Lambda/M_{\rm Pl}^4=\beta(\sin^2\theta_H)^{256}$",
        color="#2a7", fontsize=10)
ax.plot([256],[sin2**256], "o", c="#2a7", ms=7)
ax.set_xlabel("beam-splitter layer $n$ (fibre depth)")
ax.set_ylabel(r"residual intensity $(\sin^2\theta_H)^n$")
ax.set_title("Freezing factor as interferometric attenuation")
ax.set_ylim(1e-130, 2)
plt.tight_layout()
plt.savefig(OUT+"fig3_beamsplitter.png", dpi=150)
plt.close()
print("fig3_beamsplitter.png written")

# ----------------------------------------------------------------------
# Figure 4: trigger threshold vs local strain (selectivity)
# ----------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(7.0, 4.0))
h_crit = astar*np.sqrt(sin2)
sources = ["stellar\nEMRI", "IMBH\ncompanion", "SMBH\ncompanion", "SMBH-SMBH\nmerger"]
hvals   = [9.6e-8, 9.6e-5, 9.6e-3, 1e-1]
cols    = ["#27a" if h<h_crit else "#2a7" for h in hvals]
ax.bar(range(len(sources)), np.log10(hvals), color=cols, edgecolor="k", width=0.6)
ax.axhline(np.log10(h_crit), ls="--", c="#c44", lw=2)
ax.text(0.1, np.log10(h_crit)+0.2, r"$h_{\rm crit}\sim\alpha_*\sqrt{\sin^2\theta_H}\approx0.04$",
        color="#c44", fontsize=9)
ax.set_xticks(range(len(sources)))
ax.set_xticklabels(sources, fontsize=8)
ax.set_ylabel(r"$\log_{10} h_{\rm local}$ (at $3r_s$)")
ax.set_title("Selectivity: only SMBH-SMBH mergers cross the threshold")
plt.tight_layout()
plt.savefig(OUT+"fig4_threshold.png", dpi=150)
plt.close()
print("fig4_threshold.png written")
print("All figures generated.")
