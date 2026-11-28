# Šis skripts apmāca vienkāršu modeli, kas prognozē, vai iekārta sabojāsies

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

# Nolasām tīros datus
df = pd.read_csv("tirs.csv")

# Type kolonna ir teksts (L, M, H), tāpēc pārvēršam to skaitļos
df = pd.get_dummies(df, columns=["Type"])

# X = visas kolonnas, izņemot to, ko gribam prognozēt
# y = kolonna, ko gribam prognozēt (0 = nestrādā, 1 = sabojāsies)
X = df.drop(columns=["Machine failure"])
y = df["Machine failure"]

# Sadalām datus: 80% treniņam, 20% testam
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Izveidojam un apmācām vienkāršu lēmumu koka modeli
modelis = DecisionTreeClassifier(random_state=42)
modelis.fit(X_train, y_train)

# Prognozējam uz testa datiem
prognozes = modelis.predict(X_test)

# Modeļa precizitāte
precizitate = accuracy_score(y_test, prognozes)

# Bāzes līnija = cik precīzi būtu, ja vienmēr minētu biežāko atbildi (šeit 0 = nestrādā)
biezaka_atbilde = y_train.value_counts().idxmax()
bazes_linija = (y_test == biezaka_atbilde).mean()

print("Modeļa precizitāte:", round(precizitate, 4))
print("Bāzes līnija:     ", round(bazes_linija, 4))

if precizitate > bazes_linija:
    print("Modelis ir labāks par bāzes līniju.")
else:
    print("Modelis NAV labāks par bāzes līniju.")
