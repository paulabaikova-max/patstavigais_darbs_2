# Modelis no sistēmas datiem

Šis projekts parāda, kā no iekārtu sensora datiem izveidot vienkāršu modeli, kas prognozē, vai iekārta sabojāsies.

## Kas šeit ir

- `dati/` – oriģinālie dati un avota informācija
- `tirisana.py` – notīra datus un izveido `tirs.csv`
- `modelis.py` – apmāca modeli un rāda precizitāti
- `tirs.csv` – tīrie dati
- `rezultati.md` – skaidrojums un secinājumi

## Kā palaist

1. Jāuzstāda vajadzīgas bibliotēkas:
   pip install pandas scikit-learn
2. Jāpalaiž tīrīšanu:
   python tirisana.py
3. Jāpalaiž modeli:
   python modelis.py

## Bibliotēkas
- pandas
- scikit-learn
