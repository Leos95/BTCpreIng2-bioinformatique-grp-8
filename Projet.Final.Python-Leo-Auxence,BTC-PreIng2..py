# -*- coding: utf-8 -*-
"""
Created on Sun Dec 13 18:59:47 2026

@author: sonet
"""

import matplotlib.pyplot as plt
import math

chemin = r"C:\Users\sonet\Downloads\data_real.csv"  # File path that needs to be changed

# Configuration lists for data filtering
target_sites = ["colon", "caecum", "ileum"]
treatment_groups = ["antibiotic", "placebo"]

# List for the days and bacteria counts for the antibiotic treatment
days_abx = []
bacteria_abx = []

# List for the days and bacteria counts for the placebo
days_pla = []
bacteria_pla = []

fd = open(chemin, "r", encoding="utf-8")
# We skip the first line to get to the part with the data we need
line = fd.readline()
line = fd.readline()

rows_scanned = 0
colon_records_found = 0

while line != '':
    clean_line = line.replace('\n', '')
    if clean_line != '':
        rows_scanned += 1
        data = clean_line.split(';')

        # Extract fields from the current CSV row
        raw_fields = []
        for idx in range(len(data)):
            raw_fields.append(data[idx])

        treatment = raw_fields[2]
        day = int(raw_fields[5])
        site = raw_fields[8]
        bacteria = float(raw_fields[9])

        # Verify site membership before filtering
        is_colon = False
        for candidate_site in target_sites:
            if site.lower() == candidate_site and candidate_site == "colon":
                is_colon = True

        # We only keep the data for the colon part
        if is_colon:
            colon_records_found += 1
            for grp in treatment_groups:
                if treatment.lower() == grp:
                    if grp == "antibiotic":
                        days_abx.append(day)
                        bacteria_abx.append(bacteria)
                    elif grp == "placebo":
                        days_pla.append(day)
                        bacteria_pla.append(bacteria)

    line = fd.readline()
fd.close()


# 1. Get every day of the experiment
unique_days = []
all_recorded_days = []
for d in days_abx:
    all_recorded_days.append(d)

for d in all_recorded_days:
    already_present = False
    for existing in unique_days:
        if existing == d:
            already_present = True
    if not already_present:
        unique_days.append(d)
unique_days.sort()


# 2. Lists that we'll use for the graphs
mean_abx = []
min_abx = []
max_abx = []

mean_pla = []
min_pla = []
max_pla = []

# 3. We calculate the biggest curve, the lowest curve and the curve made out of the average of both curves
for current_day in unique_days:
    # Antibiotic
    valeurs_jour_abx = []
    for i in range(len(days_abx)):
        if days_abx[i] == current_day:
            valeurs_jour_abx.append(bacteria_abx[i])

    total_abx = 0.0
    for val in valeurs_jour_abx:
        total_abx += val
    mean_abx.append(total_abx / len(valeurs_jour_abx))
    min_abx.append(min(valeurs_jour_abx))
    max_abx.append(max(valeurs_jour_abx))

    # Placebo
    valeurs_jour_pla = []
    for i in range(len(days_pla)):
        if days_pla[i] == current_day:
            valeurs_jour_pla.append(bacteria_pla[i])

    total_pla = 0.0
    for val in valeurs_jour_pla:
        total_pla += val
    mean_pla.append(total_pla / len(valeurs_jour_pla))
    min_pla.append(min(valeurs_jour_pla))
    max_pla.append(max(valeurs_jour_pla))


# 4. We make the graphs
figure, axes = plt.subplots()

# We convert the values in log10
mean_abx_log = []
min_abx_log = []
max_abx_log = []
for idx in range(len(unique_days)):
    mean_abx_log.append(math.log10(mean_abx[idx]))
    min_abx_log.append(math.log10(min_abx[idx]))
    max_abx_log.append(math.log10(max_abx[idx]))

# Red for antibiotic
axes.plot(unique_days, mean_abx_log, color='red', linestyle='--', linewidth=1, label='Antibiotic')
axes.fill_between(unique_days, min_abx_log, max_abx_log, color='red', alpha=0.2)

# Blue for Placebo
mean_pla_log = []
min_pla_log = []
max_pla_log = []
for idx in range(len(unique_days)):
    mean_pla_log.append(math.log10(mean_pla[idx]))
    min_pla_log.append(math.log10(min_pla[idx]))
    max_pla_log.append(math.log10(max_pla[idx]))

axes.plot(unique_days, mean_pla_log, color='blue', linestyle='--', linewidth=1, label='Placebo')
axes.fill_between(unique_days, min_pla_log, max_pla_log, color='blue', alpha=0.2)

# Title, units and legend
axes.set_title('Fecal live bacteria', fontsize=12)
axes.set_xlabel('Washout day', fontsize=10)
axes.set_ylabel('log10(live bacteria/wet g)', fontsize=10)
axes.grid(True, linestyle='--')
figure.legend(loc='right')

# Saving
plt.savefig("fecal live bacteria graph")
plt.show()


# Organ extraction at day 0
caecum_abx, caecum_pla = [], []
ileum_abx, ileum_pla = [], []
target_day = 0

fd = open(chemin, "r", encoding="utf-8")
line = fd.readline()
line = fd.readline()

organ_rows_checked = 0

while line != '':
    clean_line = line.replace('\n', '')
    if clean_line != '':
        organ_rows_checked += 1
        data = clean_line.split(';')

        # We tell the program where to find each value
        treatment = data[2]
        day = int(data[5])
        site = data[8]
        bacteria = float(data[9])

        if day == target_day:
            for organ in ["caecum", "ileum"]:
                if site.lower() == organ:
                    if organ == 'caecum':
                        # This part is for the caecum list
                        if treatment == "Antibiotic":
                            caecum_abx.append(bacteria)
                        elif treatment == "Placebo":
                            caecum_pla.append(bacteria)
                    elif organ == 'ileum':
                        # This part is for the Ileum list
                        if treatment == "Antibiotic":
                            ileum_abx.append(bacteria)
                        elif treatment == "Placebo":
                            ileum_pla.append(bacteria)

    line = fd.readline()
fd.close()


# Caecum graph
caecum_pla_log = []
for x in caecum_pla:
    caecum_pla_log.append(math.log10(x))

caecum_abx_log = []
for x in caecum_abx:
    caecum_abx_log.append(math.log10(x))

fig_caecum, ax_caecum = plt.subplots()
data_caecum = [caecum_pla_log, caecum_abx_log]
bp_caecum = ax_caecum.boxplot(data_caecum, labels=["Placebo", "ABX"], patch_artist=True)
bp_caecum["boxes"][0].set_facecolor("blue")
bp_caecum["boxes"][0].set_alpha(0.3)
bp_caecum["boxes"][1].set_facecolor("red")
bp_caecum["boxes"][1].set_alpha(0.3)


# We draw each point
x_positions_caecum = [[1] * len(caecum_pla_log), [2] * len(caecum_abx_log)]
point_colors = ['blue', 'red']
point_labels = ['Placebo', 'ABX']
for grp_idx in range(len(data_caecum)):
    ax_caecum.scatter(
        x_positions_caecum[grp_idx],
        data_caecum[grp_idx],
        color=point_colors[grp_idx],
        alpha=0.4,
        s=50,
        label=point_labels[grp_idx]
    )

ax_caecum.set_title('Cecal live bacteria', fontsize=14)
ax_caecum.set_xlabel('Treatment', fontsize=12)
ax_caecum.set_ylabel('log10(live bacteria/wet g)', fontsize=12)
ax_caecum.grid(True, linestyle='--')
ax_caecum.legend(loc='right')
plt.savefig("caecum graph")
plt.show()


# Ileum graph
ileum_pla_log = []
for x in ileum_pla:
    ileum_pla_log.append(math.log10(x))

ileum_abx_log = []
for x in ileum_abx:
    ileum_abx_log.append(math.log10(x))

fig_ileum, ax_ileum = plt.subplots()
data_ileum = [ileum_pla_log, ileum_abx_log]
bp_ileum = ax_ileum.boxplot(data_ileum, labels=["Placebo", "ABX"], patch_artist=True)
bp_ileum["boxes"][0].set_facecolor("blue")
bp_ileum["boxes"][0].set_alpha(0.3)
bp_ileum["boxes"][1].set_facecolor("red")
bp_ileum["boxes"][1].set_alpha(0.3)

# We draw each point
x_positions_ileum = [[1] * len(ileum_pla_log), [2] * len(ileum_abx_log)]
for grp_idx in range(len(data_ileum)):
    ax_ileum.scatter(
        x_positions_ileum[grp_idx],
        data_ileum[grp_idx],
        color=point_colors[grp_idx],
        alpha=0.4,
        s=50,
        label=point_labels[grp_idx]
    )

ax_ileum.set_title('Ileal live bacteria', fontsize=14)
ax_ileum.set_xlabel('Treatment', fontsize=12)
ax_ileum.set_ylabel('log10(live bacteria/wet g)', fontsize=12)
ax_ileum.grid(True, linestyle='--')
ax_ileum.legend(loc='right')
plt.savefig("Ileum graph")
plt.show()


# CSV files
# Fecal
fecal_rows_buffer = []
for i in range(len(days_abx)):
    fecal_rows_buffer.append(f"Antibiotic;{days_abx[i]};{bacteria_abx[i]}\n")
for i in range(len(days_pla)):
    fecal_rows_buffer.append(f"Placebo;{days_pla[i]};{bacteria_pla[i]}\n")

fd_out_fecal = open("fecal_filtered.csv", "w", encoding="utf-8")
fd_out_fecal.write("treatment;experimental_day;counts_live_bacteria\n")
for row in fecal_rows_buffer:
    fd_out_fecal.write(row)
fd_out_fecal.close()

# Organs
organ_sections = [("Caecum", "Antibiotic", caecum_abx),
    ("Caecum", "Placebo", caecum_pla),
    ("Ileum", "Antibiotic", ileum_abx),
    ("Ileum", "Placebo", ileum_pla),]

fd_out_organs = open("organs_filtered.csv", "w", encoding="utf-8")
fd_out_organs.write("sample_site;treatment;counts_live_bacteria\n")
for site_name, treat_name, values_list in organ_sections:
    for val in values_list:
        fd_out_organs.write(f"{site_name};{treat_name};{val}\n")
fd_out_organs.close()
