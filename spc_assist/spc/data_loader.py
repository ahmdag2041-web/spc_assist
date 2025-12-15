"""
Veri okuma ve ön temizleme işlemleri.
CSV ve Excel dosyaları buradan yüklenir.
"""

import pandas as pd

def load_csv(path):
    """
    SPC analizi için gerekli veriyi CSV dosyasından okur.

    Beklenen kolonlar:
    - subgroup
    - value

    Parametreler:
    path (str): CSV dosyasının dosya yolu

    Dönüş:
    pandas.DataFrame
    """

    df = pd.read_csv(path, sep=";")

    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
    )

    #  aşağıda required_columns ile yaptığımızı hemen aşağıdaki if bloğu ile
    #de yapabilirdik ama daha köti bir pratik
    #if "subgroup" not in df.columns or "value" not in df.columns:

    required_columns = {"subgroup", "value"}#bu bir küme
    missing = required_columns - set(df.columns)# df(columns)yandaaki gibi panda nesnesi -->Index(['subgroup', 'value'], dtype='object')
    #onu set komutu ile {    } kümeye çeviriyoruz. Böylece 2 kümenin farkını buluyoruz

    if missing:
        raise ValueError(
            f"CSV dosyasında eksik kolon(lar) var: {missing}. "
            "Gerekli kolonlar: subgroup, value"
        )

    # value kolonunu sayısal tipe zorla
    #sayısala çevrilemeyen  her değeri Nan ile değiştirir yani hücredeki değeri Nan  yapar
    df["value"] = pd.to_numeric(df["value"], errors="coerce")

    # Sayıya çevrilemeyen değer var mı?
    #bu da df value kolonund Nan değeri var mı diye sorgular. 1 tane bile varsa
    if df["value"].isna().any():

        #raise ValueError programı bu noktada durdurur
        # bu hatay sadece print ile yazdırsaydık. Program çalışmaya devam ederdi
        raise ValueError(
            "value kolonu sayısal olmayan veya boş değerler içeriyor. "
            "Lütfen tüm ölçümlerin sayısal olduğundan emin olun."
        )



    return df



