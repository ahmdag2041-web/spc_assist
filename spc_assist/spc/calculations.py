"""
SPC hesaplamaları:
Xbar, R, kontrol limitleri.
"""

#sabitler
A2_TABLE = {
    2: 1.88,
    3: 1.023,
    4: 0.729,
    5: 0.577,
    6: 0.483,
    7: 0.419,
    8: 0.373,
    9: 0.337,
    10: 0.308
}

def calculate_xbar_r(subgroups):
    """
    Her alt grup için X̄ (ortalama) ve R (aralık) hesaplar.

    Parametre:
    subgroups (dict):
        {subgroup_id: [ölçümler]}

    Dönüş:
    dict:
        {
            subgroup_id: {
                "xbar": float,
                "r": float
            }
        }
    """

    results = {}

    for subgroup_id, values in subgroups.items():
        #her bir alt gruba ait veri setlerinin her birinin Xbar ve r sini hesaplar
        xbar = sum(values) / len(values)
        r = max(values) - min(values)

        results[subgroup_id] = {"xbar": xbar, "r": r, "values": values}  # <- values ekledik

    return results

def calculate_grand_mean_and_rbar(results):
    """
    X̄̄ (grand mean) ve R̄ (average range) hesaplar.

    Parametre:
    results (dict):
        {
            subgroup_id: {
                "xbar": float,
                "r": float
            }
        }

    Dönüş:
    tuple:
        (x_double_bar, r_bar)
    """

    # Tüm alt grup ortalamalarını ve R değerlerini listele
    subgroup_means = [stats["xbar"] for stats in results.values()]
    subgroup_ranges = [stats["r"] for stats in results.values()]

    # Grand mean ve average range hesapla
    grand_mean = sum(subgroup_means) / len(subgroup_means)
    average_range = sum(subgroup_ranges) / len(subgroup_ranges)

    return grand_mean, average_range

def calculate_control_limits(results):
    """
    Alt gruplardan X̄–R chart için kontrol limitlerini hesaplar.
    """

    # Alt grup büyüklüklerini al
    subgroup_sizes = [len(v["values"]) for v in results.values() if "values" in v]

    if not subgroup_sizes:
        subgroup_sizes = [len(v["xbar_list"]) for v in results.values() if "xbar_list" in v]

    avg_n = int(round(sum(subgroup_sizes) / len(subgroup_sizes)))
    avg_n = max(2, min(avg_n, 10))  # 2-10 arasında sabitle

    A2 = A2_TABLE[avg_n]

    # Önceki fonksiyonu çağır
    grand_mean, r_bar = calculate_grand_mean_and_rbar(results)

    # Kontrol limitleri
    UCL = grand_mean + A2 * r_bar
    LCL = grand_mean - A2 * r_bar
    CL = grand_mean

    return {"UCL": UCL, "CL": CL, "LCL": LCL}

