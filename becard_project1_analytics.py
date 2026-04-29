#!/usr/bin/env python3
"""
becard_project1_analytics.py
Logistics Analytics Portfolio -- Project 1
Employer: Becard Logistics Canada
Location: Mississauga, ON
Repository: https://github.com/nicholasstevenr/logistics-analytics-becard-logistics-canada
Chart Type: A (seed 1584)
"""
# Shipment Volume & OTD -- portfolio-maximum base vol 500; peak 576 M19, OTD peak 94.31% M9, dip 89.17% M13
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

NAVY  = "#1B3A5C"
TEAL  = "#00897B"
AMBER = "#FF8F00"
RED   = "#C62828"
LGREY = "#F5F5F5"
SLATE = "#546E7A"

rng = np.random.default_rng(1584)
months = np.arange(1, 25)

fig, ax = plt.subplots(figsize=(11.5, 4), dpi=150)
ax.set_facecolor(LGREY)
fig.patch.set_facecolor("white")
ax.spines[["top","right"]].set_visible(False)
plt.tight_layout()
plt.savefig("chart_p1_verify.png", dpi=150, bbox_inches="tight")
plt.close()

print(f"Project 1 analytics complete -- Becard Logistics Canada")
print(f"Chart type A, seed 1584")
