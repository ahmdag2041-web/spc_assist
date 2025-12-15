"""
SPC Assist – ana çalıştırma dosyası.
Tüm modülleri bir araya getirir.
"""

from spc.data_loader import load_csv
from spc.subgroup import create_subgroups
from spc.calculations import calculate_xbar_r
# from spc.calculations import calculate_grand_mean_and_rbar
from spc.calculations import calculate_control_limits
from spc.plots import plot_xbar_r_chart

def main():
    # CSV oku
    df = load_csv("C:\\Users\\ASUS\\Desktop\\Kitap1.csv")

    print("Dosyayı okuma ve dataframe'e çevirme OK")

    # Alt grupları oluştur
    subgroups = create_subgroups(df)   # ← burada oluşuyor

    print("SUBGROUPS:", subgroups)

    # X̄ ve R hesapla ve yazdır
    results = calculate_xbar_r(subgroups)

    print("RESULTS:", results)

    # Kontrol limitlerini hesapla

    control_limits = calculate_control_limits(results)
    print("CONTROL LIMITS:", control_limits)

    #X̄–R chart çizer.
    plot_xbar_r_chart(results, control_limits)

    try:
        UTL = float(input("Üst tolerans (UTL) değerini girin: "))
        LTL = float(input("Alt tolerans (LTL) değerini girin: "))
    except ValueError:
        print("Lütfen sayısal bir değer girin!")
        UTL = None
        LTL = None

    plot_xbar_r_chart(results, control_limits, UTL=UTL, LTL=LTL)


    # genelXveR=calculate_grand_mean_and_rbar(results)
    #
    # print("GENEL X VE RRESULTS:",  genelXveR)


if __name__ == "__main__":
    main()