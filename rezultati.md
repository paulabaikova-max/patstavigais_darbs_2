## Kas ir šie dati un no kurienes tie nāk?
Šie ir dati par rūpnīcas iekārtām. Katrā rindā ir sensora rādījumi (temperatūra, ātrums, griezes moments, instrumenta nodilums) un informācija, vai iekārta sabojājās. Dati ņemti no UCI Machine Learning Repository (AI4I 2020 Predictive Maintenance Dataset).

## Kas ar datiem bija nepareizi un ko es izdarīju?
Datos bija dublikāti (aptuveni 15 rindas) un trūkstošas vērtības temperatūras un torque kolonnās. Es izņēmu dublikātus un aizpildīju trūkstošās vērtības ar vidējo. Arī izņēmu identifikatoru kolonnas un detalizētos atteices tipus, jo mēs prognozējam tikai to, vai iekārta vispār sabojāsies.

## Ko modelis prognozē un cik labi?
Modelis prognozē, vai iekārta sabojāsies (0 = nē, 1 = jā).  
Modeļa precizitāte: 0.975  
Bāzes līnija: 0.9695  

Modelis ir nedaudz labāks par bāzes līniju. Tas nozīmē, ka tas darbojas, bet ne ļoti daudz labāk par vienkāršu “vienmēr saki, ka nestrādās”.

## Ja šis modelis strādātu reālā sistēmā, ko es darītu ar tā prognozi?
Ja modelis saka, ka iekārta drīz sabojāsies, tehnikis varētu ieplānot profilaktisko apkopi nākamajā naktī, kad ražošana nestāv. Tā varētu izvairīties no pēkšņas apstāšanās dienas laikā.

## Kas notiek, ja modelis kļūdās?
- **Nepamatota trauksme** (modelis saka “sabojāsies”, bet īstenībā viss kārtībā): tehnikis velti pārbauda iekārtu, tērē laiku un iespējams apstādina līniju uz īsu brīdi.  
- **Nepamanīta problēma** (modelis saka “viss kārtībā”, bet iekārta sabojājas): ražošana pēkšņi apstājas, iespējami bojājumi citām iekārtām un lielāki zaudējumi.  

Nepamanītā problēma ir sliktāka, jo pēkšņa apstāšanās maksā daudz vairāk nekā lieka pārbaude.

## Ko ar šo modeli NEDRĪKST darīt
Nedrīkst uzticēt modelim automātiski izslēgt iekārtu. Modelis nav pietiekami precīzs un kļūdas gadījumā varētu izraisīt nevajadzīgu ražošanas pārtraukumu.

## Pašvērtējums
Izdevās atrast piemērotu datu kopu un uzrakstīt vienkāršus skriptus, kas strādā.  
Neizdevās iegūt ļoti labu precizitāti – modelis tikai nedaudz pārspēj bāzes līniju.  
Nākamreiz mēģinātu izmantot citu modeli (piemēram, Random Forest) un vairāk padomāt par pazīmēm.
