# -*- coding: utf-8 -*-
"""Generate the three 1200-dpi manuscript figures for the THOR measurement audit."""
import csv
import hashlib
import json
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
S2 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段2-B-THOR职业病监测审计"
S3 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-THOR职业病监测审计"
FIG = os.path.join(S3, "figures")
os.makedirs(FIG, exist_ok=True)

annual = list(csv.DictReader(open(os.path.join(S2, "annual_panel.csv"), encoding="utf-8-sig")))
cat = list(csv.DictReader(open(os.path.join(S2, "category_panel.csv"), encoding="utf-8-sig")))
sil = list(csv.DictReader(open(os.path.join(S2, "silicosis_panel.csv"), encoding="utf-8-sig")))
res = json.load(open(os.path.join(S2, "results_stage2.json"), encoding="utf-8"))

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8.5,
    "axes.titlesize": 9.5,
    "axes.labelsize": 8.5,
    "xtick.labelsize": 7.5,
    "ytick.labelsize": 7.5,
    "legend.fontsize": 7.5,
    "axes.linewidth": 0.8,
    "savefig.dpi": 1200,
    "figure.dpi": 1200,
})
C_SWORD = "#0072B2"
C_EPIDERM = "#D55E00"
C_GREY = "#8A8A8A"
C_GREEN = "#009E73"
C_PURPLE = "#CC79A7"


def save(fig, stem):
    png = os.path.join(FIG, stem + ".png")
    tif = os.path.join(FIG, stem + ".tif")
    fig.savefig(png, dpi=1200, bbox_inches="tight", facecolor="white")
    fig.savefig(tif, dpi=1200, bbox_inches="tight", facecolor="white", pil_kwargs={"compression": "tiff_lzw"})
    plt.close(fig)
    return png, tif


sources = {}

# ---------------------------------------------------------------- Figure 1
fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.1), sharey=False)
for ax, scheme, color, title, ymax in [
    (axes[0], "sword", C_SWORD, "A  SWORD", 3800),
    (axes[1], "epiderm", C_EPIDERM, "B  EPIDERM", 3200),
]:
    rows = sorted([r for r in annual if r["series"] == scheme], key=lambda r: int(r["year"]))
    yrs = [int(r["year"]) for r in rows]
    diag = [int(r["diagnoses"]) for r in rows]
    ind = [int(r["individuals"]) for r in rows]
    ax.axvspan(2018.5, 2025.5, color="#EFEFEF", zorder=0)
    ax.plot(yrs, diag, color=color, lw=1.6, marker="o", ms=2.6, label="Diagnoses")
    ax.plot(yrs, ind, color=color, lw=1.0, ls="--", alpha=0.75, label="Individuals")
    for y, v in [(2019, diag[yrs.index(2019)]), (2020, diag[yrs.index(2020)]), (2025, diag[yrs.index(2025)])]:
        ax.annotate(f"{v:,}", (y, v), textcoords="offset points", xytext=(0, -11 if y != 2020 else 8),
                    ha="center", fontsize=6.6, color="#222222")
    ax.set_title(title, loc="left", fontweight="bold")
    ax.set_xlabel("Year")
    ax.set_ylabel("Count")
    ax.set_xlim(yrs[0] - 0.7, yrs[-1] + 0.7)
    ax.set_ylim(0, ymax)
    ax.set_xticks([1999, 2004, 2009, 2014, 2019, 2025] if scheme == "sword" else [1998, 2004, 2009, 2014, 2019, 2025])
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(loc="lower left", frameon=False, handlelength=1.6)
    ax.text(2018.8, ymax * 0.94, "main window", fontsize=6.5, color="#555555", ha="left", va="top")
fig.tight_layout(w_pad=1.8)
save(fig, "Figure1")

src1 = os.path.join(FIG, "Figure1_source.csv")
with open(src1, "w", encoding="utf-8", newline="") as fh:
    wr = csv.writer(fh)
    wr.writerow(["scheme", "year", "diagnoses", "individuals"])
    for r in annual:
        wr.writerow([r["series"], r["year"], r["diagnoses"], r["individuals"]])
sources["Figure1"] = {"source_csv": src1, "n_rows": len(annual)}

# ---------------------------------------------------------------- Figure 2
def top_rows(scheme):
    d = {}
    for r in cat:
        if r["level"] == "top" and r["sex"] == "Total" and r["series"] == scheme:
            d.setdefault(r["category"], {})[int(r["year"])] = int(r["count"])
    rows = [(c, v[2019], v[2025]) for c, v in d.items() if 2019 in v and 2025 in v]
    rows.sort(key=lambda x: (x[1] - x[2]), reverse=True)
    return rows

fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.3), gridspec_kw={"width_ratios": [1.15, 1.0]})
for ax, scheme, color, title in [
    (axes[0], "sword", C_SWORD, "A  SWORD"),
    (axes[1], "epiderm", C_EPIDERM, "B  EPIDERM"),
]:
    rows = top_rows(scheme)
    labels = [r[0].replace("Non-malignant pleural disease", "Non-malignant pleural dis.")
              .replace("Pneumoconiosis (Total)", "Pneumoconiosis")
              .replace("Bronchitis/emphysema (COPD)", "COPD")
              .replace("Hypersensitivity pneumonitis", "Hypersens. pneumonitis")
              .replace("Contact dermatitis", "Contact dermatitis")
              .replace("Contact urticaria", "Contact urticaria")
              .replace("Folliculitis/acne", "Folliculitis/acne")
              .replace("Mechanical – traumatic", "Mechanical/traumatic") for r in rows]
    y = np.arange(len(rows))[::-1]
    h = 0.38
    ax.barh(y + h / 2, [r[1] for r in rows], height=h, color=color, alpha=0.45, label="2019")
    ax.barh(y - h / 2, [r[2] for r in rows], height=h, color=color, alpha=0.95, label="2025")
    total_delta = sum(r[2] for r in rows) - sum(r[1] for r in rows)
    for yi, (c, a, b) in zip(y, rows):
        ch = b - a
        contrib = ch / total_delta * 100
        ax.text(max(a, b) + max(r[1] for r in rows) * 0.02, yi, f"{contrib:+.1f}%", va="center", fontsize=6.4, color="#333333")
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=6.8)
    ax.set_xlabel("Diagnoses")
    ax.set_title(title, loc="left", fontweight="bold")
    ax.spines[["top", "right"]].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.legend(loc="lower right", frameon=False)
    ax.set_xlim(0, max(r[1] for r in rows) * 1.28)
fig.tight_layout(w_pad=1.4)
save(fig, "Figure2")

src2 = os.path.join(FIG, "Figure2_source.csv")
with open(src2, "w", encoding="utf-8", newline="") as fh:
    wr = csv.writer(fh)
    wr.writerow(["scheme", "category", "count_2019", "count_2025", "change", "contribution_pct"])
    for scheme in ["sword", "epiderm"]:
        rows = top_rows(scheme)
        td = sum(r[2] for r in rows) - sum(r[1] for r in rows)
        for c, a, b in rows:
            wr.writerow([scheme, c, a, b, b - a, round((b - a) / td * 100, 2)])
sources["Figure2"] = {"source_csv": src2, "n_rows": sum(len(top_rows(s)) for s in ["sword", "epiderm"])}

# ---------------------------------------------------------------- Figure 3
years = [int(r["year"]) for r in sil]
eng = [int(r["engineered_stone"]) for r in sil]
non = [int(r["not_engineered_stone"]) for r in sil]
tot = [int(r["silicosis_total"]) for r in sil]
share = [float(r["engineered_share_of_silicosis_pct"]) for r in sil]
idx = [i for i, y in enumerate(years) if y >= 2015]
yrs15 = [years[i] for i in idx]

fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.0), gridspec_kw={"width_ratios": [1.25, 0.85]})
ax = axes[0]
x = np.arange(len(yrs15))
ax.bar(x, [eng[i] for i in idx], color=C_SWORD, label="Engineered stone")
ax.bar(x, [non[i] for i in idx], bottom=[eng[i] for i in idx], color="#BDBDBD", label="Non-engineered stone")
ax.set_xticks(x)
ax.set_xticklabels([str(y) for y in yrs15])
ax.set_ylabel("Silicosis diagnoses")
ax.set_xlabel("Year")
ax.set_ylim(0, 68)
ax.set_title("A  Silicosis by engineered stone", loc="left", fontweight="bold")
ax.spines[["top", "right"]].set_visible(False)
ax.legend(loc="upper left", frameon=False, fontsize=6.4)
ax2 = ax.twinx()
ax2.plot(x, [share[i] for i in idx], color=C_EPIDERM, marker="o", ms=3.2, lw=1.4, label="Engineered share (%)")
ax2.set_ylabel("Engineered-stone share of silicosis (%)", color=C_EPIDERM)
ax2.tick_params(axis="y", colors=C_EPIDERM)
ax2.set_ylim(0, 50)
for xi, i in zip(x, idx):
    if eng[i] > 0:
        ax.text(xi, eng[i] + 1.5, str(eng[i]), ha="center", fontsize=6.6, color=C_SWORD)
ax2.annotate("40.82%", (x[-1], share[idx[-1]]), textcoords="offset points", xytext=(-12, 6), fontsize=6.6, color=C_EPIDERM)

ax = axes[1]
labels = ["2025 count", "Cumulative", "Share (%)"]
tv = [20, 44, 40.82]
rv = [19, 43, 38.78]
xi = np.arange(3)
ax.bar(xi - 0.18, tv, width=0.34, color=C_SWORD, label="THORR01 table")
ax.bar(xi + 0.18, rv, width=0.34, color=C_EPIDERM, label="HSE silicosis report")
for i, (a, b) in enumerate(zip(tv, rv)):
    ax.text(i - 0.18, a + 1, f"{a:g}", ha="center", fontsize=6.5)
    ax.text(i + 0.18, b + 1, f"{b:g}", ha="center", fontsize=6.5)
ax.set_xticks(xi)
ax.set_xticklabels(labels, fontsize=7.0)
ax.set_ylim(0, 64)
ax.set_title("B  Dual reporting", loc="left", fontweight="bold")
ax.set_ylabel("Count or %")
ax.spines[["top", "right"]].set_visible(False)
ax.legend(loc="upper left", frameon=False, fontsize=6.6)
fig.tight_layout(w_pad=1.6)
save(fig, "Figure3")

src3 = os.path.join(FIG, "Figure3_source.csv")
with open(src3, "w", encoding="utf-8", newline="") as fh:
    wr = csv.writer(fh)
    wr.writerow(["year", "engineered_stone", "not_engineered_stone", "silicosis_total", "engineered_share_of_silicosis_pct", "silicosis_share_of_pneumoconiosis_pct"])
    for r in sil:
        wr.writerow([r["year"], r["engineered_stone"], r["not_engineered_stone"], r["silicosis_total"],
                     r["engineered_share_of_silicosis_pct"], r["silicosis_share_of_pneumoconiosis_pct"]])
sources["Figure3"] = {"source_csv": src3, "n_rows": len(sil)}

# figure_sources.json
def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

manifest = {}
for stem in ["Figure1", "Figure2", "Figure3"]:
    manifest[stem] = {
        "png": f"figures/{stem}.png",
        "tif": f"figures/{stem}.tif",
        "png_sha256": sha(os.path.join(FIG, stem + ".png")),
        "tif_sha256": sha(os.path.join(FIG, stem + ".tif")),
        "source_csv": f"figures/{stem}_source.csv",
        "source_csv_sha256": sha(sources[stem]["source_csv"]),
        "n_rows": sources[stem]["n_rows"],
    }
json.dump({"generated_at": "2026-12-27", "dpi": 1200, "script": "make_figures_thor_oem.py", "figures": manifest},
          open(os.path.join(FIG, "figure_sources.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("figures written", list(manifest.keys()))
