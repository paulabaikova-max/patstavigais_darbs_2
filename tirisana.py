# Šis skripts notīra datus un saglabā tīru versiju failā tirs.csv

import pandas as pd

# Nolasām neapstrādātos datus
df = pd.read_csv("dati/machine_failure_raw.csv")

print("Rindu skaits sākumā:", len(df))

# 1. solis - izņemam dublikātus
# Datos bija dublikāti (iespējams, dati tika ierakstīti divreiz), tāpēc izņemam tos
df = df.drop_duplicates()

# 2. solis - aizpildām trūkstošās temperatūras vērtības ar vidējo
# Dažās rindās temperatūra nav norādīta, tāpēc aizpildām ar vidējo vērtību, lai nezaudētu pārāk daudz rindu
df["Air temperature [K]"] = df["Air temperature [K]"].fillna(df["Air temperature [K]"].mean())
df["Process temperature [K]"] = df["Process temperature [K]"].fillna(df["Process temperature [K]"].mean())

# 3. solis - aizpildām trūkstošās torque vērtības ar vidējo
# Torque arī dažās vietās trūka, tāpēc aizpildām
df["Torque [Nm]"] = df["Torque [Nm]"].fillna(df["Torque [Nm]"].mean())

# 4. solis - izņemam kolonnas, kas mums nav vajadzīgas modelim
# UDI un Product ID ir tikai identifikatori, TWF, HDF utt. ir detalizēti atteices veidi, mēs prognozēsim tikai Machine failure
df = df.drop(columns=["UDI", "Product ID", "TWF", "HDF", "PWF", "OSF", "RNF"])

# Saglabājam tīro failu
df.to_csv("tirs.csv", index=False)

print("Rindu skaits beigās:", len(df))
print("Tīrais fails saglabāts kā tirs.csv")
