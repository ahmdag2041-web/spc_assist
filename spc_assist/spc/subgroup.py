"""
Alt grup oluşturma ve doğrulama işlemleri.
SPC analizinde kullanılan subgroup mantığını yönetir.
"""

def create_subgroups(df):
    """
    Ölçüm verilerini subgroup (rasyonel alt grup) bazında ayırır.

    Parametreler:
    df (pandas.DataFrame):
        - subgroup: alt grup kimliği
        - value: ölçüm değeri

    Dönüş:
    dict
        Anahtar: subgroup
        Değer: ölçüm değerlerinin listesi
    """
    subgroups = {}

    for name, group in df.groupby("subgroup"):#subgroup'taki değeri referans alarak alt gruplar yap
        subgroups[name] = group["value"].tolist()#value değerlerini normal python listesi içinde biriktir

    return subgroups