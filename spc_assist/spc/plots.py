"""
SPC kontrol grafiklerinin çizimi.
Xbar ve R grafikleri burada oluşturulur.
"""
import matplotlib.pyplot as plt


def plot_xbar_r_chart(results, control_limits, UTL=None, LTL=None):
    """
    X̄–R chart çizer, opsiyonel olarak UTL ve LTL gösterir.

    Parametreler:
        results (dict):
            {
                subgroup_id: {"xbar": float, "r": float, "values": list}
            }
        control_limits (dict):
            {"UCL": float, "CL": float, "LCL": float}
        UTL (float, optional): Üst spesifikasyon limiti
        LTL (float, optional): Alt spesifikasyon limiti
    """

    import matplotlib.pyplot as plt

    # Alt grup ID’leri ve X̄ değerleri
    subgroup_ids = list(results.keys())
    xbars = [v["xbar"] for v in results.values()]

    # Kontrol limitleri
    CL = control_limits["CL"]
    UCL = control_limits["UCL"]
    LCL = control_limits["LCL"]

    plt.figure(figsize=(10, 6))
    plt.plot(subgroup_ids, xbars, marker='o', linestyle='-', color='blue', label='X̄')

    # Kontrol limitleri
    plt.axhline(CL, color='green', linestyle='--', label='CL')
    plt.axhline(UCL, color='red', linestyle='--', label='UCL')
    plt.axhline(LCL, color='red', linestyle='--', label='LCL')

    # Opsiyonel: spesifikasyon limitleri
    if UTL is not None:
        plt.axhline(UTL, color='orange', linestyle='-.', label='UTL')
    if LTL is not None:
        plt.axhline(LTL, color='orange', linestyle='-.', label='LTL')

    plt.title("X̄–R Chart")
    plt.xlabel("Alt Grup")
    plt.ylabel("X̄ Değeri")
    plt.xticks(subgroup_ids)
    plt.legend()
    plt.grid(True)
    plt.show()
