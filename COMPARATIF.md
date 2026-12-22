# GRESIL en direct contre chaque modèle météo — Grenoble

Prévisions de GRESIL réellement publiées (journal de production, 1769 enregistrements du 09/10/2026 16 h UTC au 22/12/2026 18 h UTC), comparées à ce que chaque modèle météo annonçait avec la même avance (Open-Meteo Previous Runs) et à la station GRENOBLE-CEA-RADOME (dernière mesure : 22/12/2026 05 h UTC ; ciel : satellite). Tous notés sur les mêmes cas. Rien n'est rejoué pour GRESIL.

## Résumé

« Meilleur modèle seul » = le meilleur des modèles sur cette ligne, choisi après coup (avantage aux modèles). Écart : positif = GRESIL meilleur ; entre crochets, intervalle à 90 % par tirage de jours entiers. « Bat » = nombre de modèles que GRESIL dépasse.

| Échéance | Variable | GRESIL | Meilleur modèle seul | Écart [90 %] | Bat | Cas | Verdict |
|---|---|---|---|---|---|---|---|
| Veille, heure par heure | Ciel /100 | 81,3 | 80,6 (ecmwf_ifs025) | +0,7 [-2,4 ; 3,9] | 14/14 | 538 (72 j) | pas de différence sûre |
| Veille, heure par heure | Pluie, réussite % | 50,9 | 49,1 (icon_eu) | +1,8 [-3,0 ; 6,7] | 14/14 | 1720 (73 j), 284 avec pluie | pas de différence sûre |
| Veille, heure par heure | Température, erreur °C | 1,38 | 1,38 (icon_d2) | −0,00 [-0,12 ; 0,13] | 12/14 | 1720 (73 j) | pas de différence sûre |
| Veille, heure par heure | Vent, erreur m/s | 0,72 | 0,97 (icon_eu) | +0,25 [0,19 ; 0,31] | 14/14 | 1720 (73 j) | GRESIL meilleur |
| Veille, heure par heure | Rafales, erreur m/s | 1,62 | 2,26 (meteoswiss_icon_ch2) | +0,64 [0,49 ; 0,78] | 12/12 | 1720 (73 j) | GRESIL meilleur |
| Demi-journées J+1 | Ciel /100 | 81,7 | 78,6 (ecmwf_ifs025) | +3,1 [-0,8 ; 7,3] | 9/9 | 144 (72 j) | pas de différence sûre |
| Demi-journées J+1 | Température, erreur °C | 1,02 | 1,17 (icon_seamless) | +0,15 [0,02 ; 0,27] | 9/9 | 144 (72 j) | GRESIL meilleur |
| Demi-journées J+2 | Ciel /100 | 79,2 | 78,9 (ecmwf_ifs025) | +0,3 [-3,7 ; 4,6] | 9/9 | 142 (71 j) | pas de différence sûre |
| Demi-journées J+2 | Température, erreur °C | 1,23 | 1,32 (icon_seamless) | +0,09 [-0,08 ; 0,26] | 9/9 | 142 (71 j) | pas de différence sûre |
| Demi-journées J+3 | Ciel /100 | 75,9 | 74,7 (ecmwf_ifs025) | +1,2 [-4,2 ; 7,1] | 9/9 | 140 (70 j) | pas de différence sûre |
| Demi-journées J+3 | Température, erreur °C | 1,38 | 1,38 (icon_seamless) | +0,00 [-0,16 ; 0,17] | 9/9 | 140 (70 j) | pas de différence sûre |
| Demi-journées J+4 | Ciel /100 | 71,4 | 70,9 (ecmwf_ifs025) | +0,4 [-5,1 ; 5,7] | 8/8 | 137 (69 j) | pas de différence sûre |
| Demi-journées J+4 | Température, erreur °C | 1,46 | 1,51 (meteoswiss_icon_seamless) | +0,04 [-0,17 ; 0,25] | 8/8 | 137 (69 j) | pas de différence sûre |
| Demi-journées J+5 | Ciel /100 | 64,8 | 69,6 (ecmwf_aifs025_single) | −4,9 [-11,3 ; 1,3] | 5/6 | 136 (68 j) | pas de différence sûre |
| Demi-journées J+5 | Température, erreur °C | 1,66 | 1,73 (ecmwf_ifs025) | +0,06 [-0,15 ; 0,29] | 6/6 | 136 (68 j) | pas de différence sûre |
| Demi-journées J+6 | Ciel /100 | 62,4 | 65,5 (ecmwf_aifs025_single) | −3,1 [-9,5 ; 3,6] | 5/6 | 134 (67 j) | pas de différence sûre |
| Demi-journées J+6 | Température, erreur °C | 1,75 | 1,85 (ecmwf_aifs025_single) | +0,10 [-0,22 ; 0,41] | 6/6 | 134 (67 j) | pas de différence sûre |
| Demi-journées J+7 | Ciel /100 | 60,1 | 61,1 (ecmwf_aifs025_single) | −1,0 [-7,3 ; 5,3] | 3/4 | 132 (66 j) | pas de différence sûre |
| Demi-journées J+7 | Température, erreur °C | 1,69 | 2,02 (ecmwf_aifs025_single) | +0,33 [0,03 ; 0,63] | 4/4 | 132 (66 j) | GRESIL meilleur |
| 2 prochaines heures | Pluie, réussite % | 58,2 | 51,9 (meteofrance_arome_france) | +6,3 [2,7 ; 9,7] | 8/8 | 9930 (75 j), 1153 avec pluie | GRESIL meilleur |

Ciel = soleil / mitigé / couvert / pluie, de jour seulement, crédit partiel entre catégories voisines. Réussite pluie = cas de pluie bien annoncés / (bien annoncés + manqués + fausses alertes) ; pluie = au moins 0.2 mm dans l'heure, 0.05 mm par tranche de 20 min.

## Contre quatre modèles connus, un par un

Météo-France (meteofrance_seamless), ECMWF IFS (européen), ICON (allemand, icon_seamless), GFS (américain). Mêmes cas que le résumé, même lecture de l'écart.

| Échéance | Variable | Modèle | GRESIL | Modèle | Écart [90 %] | Verdict |
|---|---|---|---|---|---|---|
| Veille, heure par heure | Ciel /100 | meteofrance_seamless | 81,3 | 72,5 | +8,8 [5,1 ; 13,1] | GRESIL meilleur |
| Veille, heure par heure | Ciel /100 | ecmwf_ifs025 | 81,3 | 80,6 | +0,7 [-2,4 ; 3,9] | pas de différence sûre |
| Veille, heure par heure | Ciel /100 | icon_seamless | 81,3 | 73,8 | +7,6 [4,0 ; 11,3] | GRESIL meilleur |
| Veille, heure par heure | Ciel /100 | gfs_seamless | 81,3 | 73,4 | +7,9 [4,1 ; 12,0] | GRESIL meilleur |
| Veille, heure par heure | Pluie, réussite % | meteofrance_seamless | 50,9 | 43,4 | +7,5 [1,9 ; 13,5] | GRESIL meilleur |
| Veille, heure par heure | Pluie, réussite % | ecmwf_ifs025 | 50,9 | 45,4 | +5,5 [-0,5 ; 11,7] | pas de différence sûre |
| Veille, heure par heure | Pluie, réussite % | icon_seamless | 50,9 | 42,9 | +7,9 [3,0 ; 13,1] | GRESIL meilleur |
| Veille, heure par heure | Pluie, réussite % | gfs_seamless | 50,9 | 46,8 | +4,1 [-0,8 ; 8,9] | pas de différence sûre |
| Veille, heure par heure | Température, erreur °C | meteofrance_seamless | 1,38 | 1,41 | +0,04 [-0,09 ; 0,15] | pas de différence sûre |
| Veille, heure par heure | Température, erreur °C | ecmwf_ifs025 | 1,38 | 1,55 | +0,17 [0,02 ; 0,33] | GRESIL meilleur |
| Veille, heure par heure | Température, erreur °C | icon_seamless | 1,38 | 1,38 | −0,00 [-0,12 ; 0,13] | pas de différence sûre |
| Veille, heure par heure | Température, erreur °C | gfs_seamless | 1,38 | 1,67 | +0,29 [0,14 ; 0,44] | GRESIL meilleur |
| Veille, heure par heure | Vent, erreur m/s | meteofrance_seamless | 0,72 | 1,49 | +0,77 [0,61 ; 0,95] | GRESIL meilleur |
| Veille, heure par heure | Vent, erreur m/s | ecmwf_ifs025 | 0,72 | 1,21 | +0,49 [0,39 ; 0,58] | GRESIL meilleur |
| Veille, heure par heure | Vent, erreur m/s | icon_seamless | 0,72 | 1,12 | +0,40 [0,29 ; 0,53] | GRESIL meilleur |
| Veille, heure par heure | Vent, erreur m/s | gfs_seamless | 0,72 | 0,99 | +0,27 [0,22 ; 0,32] | GRESIL meilleur |
| Veille, heure par heure | Rafales, erreur m/s | meteofrance_seamless | 1,62 | 2,44 | +0,82 [0,67 ; 0,97] | GRESIL meilleur |
| Veille, heure par heure | Rafales, erreur m/s | icon_seamless | 1,62 | 2,30 | +0,68 [0,54 ; 0,83] | GRESIL meilleur |
| Veille, heure par heure | Rafales, erreur m/s | gfs_seamless | 1,62 | 3,64 | +2,02 [1,76 ; 2,27] | GRESIL meilleur |
| Demi-journées J+1 | Ciel /100 | meteofrance_seamless | 81,7 | 77,0 | +4,7 [-0,3 ; 9,7] | pas de différence sûre |
| Demi-journées J+1 | Ciel /100 | ecmwf_ifs025 | 81,7 | 78,6 | +3,1 [-0,8 ; 7,3] | pas de différence sûre |
| Demi-journées J+1 | Ciel /100 | icon_seamless | 81,7 | 75,3 | +6,5 [2,5 ; 10,8] | GRESIL meilleur |
| Demi-journées J+1 | Ciel /100 | gfs_seamless | 81,7 | 74,5 | +7,2 [3,3 ; 11,3] | GRESIL meilleur |
| Demi-journées J+1 | Température, erreur °C | meteofrance_seamless | 1,02 | 1,28 | +0,25 [0,12 ; 0,38] | GRESIL meilleur |
| Demi-journées J+1 | Température, erreur °C | ecmwf_ifs025 | 1,02 | 1,31 | +0,28 [0,11 ; 0,45] | GRESIL meilleur |
| Demi-journées J+1 | Température, erreur °C | icon_seamless | 1,02 | 1,17 | +0,15 [0,02 ; 0,27] | GRESIL meilleur |
| Demi-journées J+1 | Température, erreur °C | gfs_seamless | 1,02 | 1,61 | +0,58 [0,38 ; 0,79] | GRESIL meilleur |
| Demi-journées J+3 | Ciel /100 | meteofrance_seamless | 75,9 | 69,3 | +6,6 [0,5 ; 13,0] | GRESIL meilleur |
| Demi-journées J+3 | Ciel /100 | ecmwf_ifs025 | 75,9 | 74,7 | +1,2 [-4,2 ; 7,1] | pas de différence sûre |
| Demi-journées J+3 | Ciel /100 | icon_seamless | 75,9 | 70,9 | +5,0 [-1,1 ; 11,1] | pas de différence sûre |
| Demi-journées J+3 | Ciel /100 | gfs_seamless | 75,9 | 73,0 | +2,9 [-2,6 ; 8,4] | pas de différence sûre |
| Demi-journées J+3 | Température, erreur °C | meteofrance_seamless | 1,38 | 1,74 | +0,36 [0,21 ; 0,51] | GRESIL meilleur |
| Demi-journées J+3 | Température, erreur °C | ecmwf_ifs025 | 1,38 | 1,57 | +0,19 [-0,03 ; 0,41] | pas de différence sûre |
| Demi-journées J+3 | Température, erreur °C | icon_seamless | 1,38 | 1,38 | +0,00 [-0,16 ; 0,17] | pas de différence sûre |
| Demi-journées J+3 | Température, erreur °C | gfs_seamless | 1,38 | 1,78 | +0,40 [0,20 ; 0,60] | GRESIL meilleur |
| Demi-journées J+5 | Ciel /100 | ecmwf_ifs025 | 64,8 | 63,4 | +1,4 [-4,3 ; 6,8] | pas de différence sûre |
| Demi-journées J+5 | Ciel /100 | icon_seamless | 64,8 | 61,8 | +3,0 [-4,3 ; 10,4] | pas de différence sûre |
| Demi-journées J+5 | Ciel /100 | gfs_seamless | 64,8 | 62,7 | +2,1 [-5,2 ; 9,0] | pas de différence sûre |
| Demi-journées J+5 | Température, erreur °C | ecmwf_ifs025 | 1,66 | 1,73 | +0,06 [-0,15 ; 0,29] | pas de différence sûre |
| Demi-journées J+5 | Température, erreur °C | icon_seamless | 1,66 | 1,82 | +0,15 [-0,10 ; 0,42] | pas de différence sûre |
| Demi-journées J+5 | Température, erreur °C | gfs_seamless | 1,66 | 2,09 | +0,43 [0,20 ; 0,65] | GRESIL meilleur |
| Demi-journées J+7 | Ciel /100 | ecmwf_ifs025 | 60,1 | 57,9 | +2,2 [-5,6 ; 9,8] | pas de différence sûre |
| Demi-journées J+7 | Ciel /100 | gfs_seamless | 60,1 | 48,3 | +11,8 [2,0 ; 21,5] | GRESIL meilleur |
| Demi-journées J+7 | Température, erreur °C | ecmwf_ifs025 | 1,69 | 2,07 | +0,38 [0,15 ; 0,61] | GRESIL meilleur |
| Demi-journées J+7 | Température, erreur °C | gfs_seamless | 1,69 | 2,40 | +0,71 [0,38 ; 1,02] | GRESIL meilleur |
| 2 prochaines heures | Pluie, réussite % | meteofrance_seamless | 58,2 | 51,0 | +7,1 [2,2 ; 11,7] | GRESIL meilleur |
| 2 prochaines heures | Pluie, réussite % | ecmwf_ifs025 | 58,2 | 38,2 | +19,9 [14,3 ; 24,8] | GRESIL meilleur |
| 2 prochaines heures | Pluie, réussite % | meteofrance_arome_france | 58,2 | 51,9 | +6,3 [2,7 ; 9,7] | GRESIL meilleur |
| 2 prochaines heures | Pluie, réussite % | icon_d2 | 58,2 | 48,6 | +9,6 [6,5 ; 12,2] | GRESIL meilleur |

## Veille pour le lendemain, heure par heure : tous les modèles

| Source | Ciel /100 | Pluie, réussite % | Température, erreur °C | Vent, erreur m/s | Rafales, erreur m/s |
|---|---|---|---|---|---|
| GRESIL | **81,3** | **50,9** | 1,38 | **0,72** | **1,62** |
| ecmwf_aifs025_single | 75,8 | 46,0 | 2,01 | 1,06 | - |
| ecmwf_ifs025 | 80,6 | 45,4 | 1,55 | 1,21 | - |
| gem_seamless | 75,8 | 46,0 | 1,56 | 1,19 | 3,86 |
| gfs_seamless | 73,4 | 46,8 | 1,67 | 0,99 | 3,64 |
| icon_d2 | 73,8 | 42,9 | **1,38** | 1,12 | 2,30 |
| icon_eu | 75,1 | 49,1 | 1,45 | 0,97 | 2,60 |
| icon_seamless | 73,8 | 42,9 | **1,38** | 1,12 | 2,30 |
| knmi_harmonie_arome_europe | 72,8 | 42,3 | 1,84 | 1,51 | 2,92 |
| meteofrance_arome_france | 72,6 | 43,6 | 1,41 | 1,20 | 2,44 |
| meteofrance_arpege_europe | 72,4 | 42,4 | 1,60 | 1,48 | 3,49 |
| meteofrance_seamless | 72,5 | 43,4 | 1,41 | 1,49 | 2,44 |
| meteoswiss_icon_ch2 | 77,2 | 47,1 | 1,41 | 1,16 | 2,26 |
| meteoswiss_icon_seamless | 77,2 | 47,1 | 1,41 | 1,16 | 2,26 |
| ukmo_seamless | 74,2 | 45,8 | 1,53 | 1,08 | 2,71 |

Cas notés : Ciel /100 538 ; Pluie, réussite % 1720 ; Température, erreur °C 1720 ; Vent, erreur m/s 1720 ; Rafales, erreur m/s 1720.
Écartés faute de données sur la période (au moins une variable) : ecmwf_aifs025_single, ecmwf_ifs025.

## Demi-journées J+1 : tous les modèles

| Source | Ciel /100 | Température, erreur °C |
|---|---|---|
| GRESIL | **81,7** | **1,02** |
| ecmwf_aifs025_single | 75,7 | 1,86 |
| ecmwf_ifs025 | 78,6 | 1,31 |
| gem_seamless | 76,7 | 1,49 |
| gfs_seamless | 74,5 | 1,61 |
| icon_eu | 75,4 | 1,30 |
| icon_seamless | 75,3 | 1,17 |
| meteofrance_seamless | 77,0 | 1,28 |
| meteoswiss_icon_seamless | 77,8 | 1,27 |
| ukmo_seamless | 76,6 | 1,37 |

Cas notés : Ciel /100 144 ; Température, erreur °C 144.

## Demi-journées J+2 : tous les modèles

| Source | Ciel /100 | Température, erreur °C |
|---|---|---|
| GRESIL | **79,2** | **1,23** |
| ecmwf_aifs025_single | 72,3 | 1,93 |
| ecmwf_ifs025 | 78,9 | 1,42 |
| gem_seamless | 73,2 | 1,49 |
| gfs_seamless | 74,0 | 1,69 |
| icon_eu | 72,4 | 1,32 |
| icon_seamless | 72,4 | 1,32 |
| meteofrance_seamless | 73,6 | 1,64 |
| meteoswiss_icon_seamless | 78,1 | 1,41 |
| ukmo_seamless | 69,4 | 1,44 |

Cas notés : Ciel /100 142 ; Température, erreur °C 142.

## Demi-journées J+3 : tous les modèles

| Source | Ciel /100 | Température, erreur °C |
|---|---|---|
| GRESIL | **75,9** | **1,38** |
| ecmwf_aifs025_single | 72,1 | 1,83 |
| ecmwf_ifs025 | 74,7 | 1,57 |
| gem_seamless | 66,9 | 1,61 |
| gfs_seamless | 73,0 | 1,78 |
| icon_eu | 70,9 | 1,38 |
| icon_seamless | 70,9 | 1,38 |
| meteofrance_seamless | 69,3 | 1,74 |
| meteoswiss_icon_seamless | 73,3 | 1,50 |
| ukmo_seamless | 68,1 | 1,56 |

Cas notés : Ciel /100 140 ; Température, erreur °C 140.

## Demi-journées J+4 : tous les modèles

| Source | Ciel /100 | Température, erreur °C |
|---|---|---|
| GRESIL | **71,4** | **1,46** |
| ecmwf_aifs025_single | 70,5 | 1,81 |
| ecmwf_ifs025 | 70,9 | 1,60 |
| gem_seamless | 65,5 | 1,66 |
| gfs_seamless | 68,3 | 1,80 |
| icon_eu | 67,4 | 1,73 |
| icon_seamless | 67,4 | 1,73 |
| meteoswiss_icon_seamless | 65,3 | 1,51 |
| ukmo_seamless | 64,3 | 1,73 |

Cas notés : Ciel /100 137 ; Température, erreur °C 137.
Écartés faute de données sur la période (au moins une variable) : meteofrance_seamless.

## Demi-journées J+5 : tous les modèles

| Source | Ciel /100 | Température, erreur °C |
|---|---|---|
| GRESIL | 64,8 | **1,66** |
| ecmwf_aifs025_single | **69,6** | 1,82 |
| ecmwf_ifs025 | 63,4 | 1,73 |
| gem_seamless | 60,5 | 1,89 |
| gfs_seamless | 62,7 | 2,09 |
| icon_seamless | 61,8 | 1,82 |
| ukmo_seamless | 57,1 | 2,02 |

Cas notés : Ciel /100 136 ; Température, erreur °C 136.
Écartés faute de données sur la période (au moins une variable) : icon_eu, meteofrance_seamless, meteoswiss_icon_seamless.

## Demi-journées J+6 : tous les modèles

| Source | Ciel /100 | Température, erreur °C |
|---|---|---|
| GRESIL | 62,4 | **1,75** |
| ecmwf_aifs025_single | **65,5** | 1,85 |
| ecmwf_ifs025 | 61,1 | 1,94 |
| gem_seamless | 62,2 | 2,02 |
| gfs_seamless | 51,9 | 2,46 |
| icon_seamless | 54,8 | 2,52 |
| ukmo_seamless | 52,2 | 2,10 |

Cas notés : Ciel /100 134 ; Température, erreur °C 134.
Écartés faute de données sur la période (au moins une variable) : icon_eu, meteofrance_seamless, meteoswiss_icon_seamless.

## Demi-journées J+7 : tous les modèles

| Source | Ciel /100 | Température, erreur °C |
|---|---|---|
| GRESIL | 60,1 | **1,69** |
| ecmwf_aifs025_single | **61,1** | 2,02 |
| ecmwf_ifs025 | 57,9 | 2,07 |
| gem_seamless | 53,3 | 2,32 |
| gfs_seamless | 48,3 | 2,40 |

Cas notés : Ciel /100 132 ; Température, erreur °C 132.
Écartés faute de données sur la période (au moins une variable) : icon_eu, icon_seamless, meteofrance_seamless, meteoswiss_icon_seamless, ukmo_seamless.

## Pluie dans les 2 heures (tranches de 20 min) : toutes les sources

| Source | Pluie, réussite % |
|---|---|
| GRESIL | **58,2** |
| dmi_harmonie_arome_europe | 46,3 |
| ecmwf_ifs025 | 38,2 |
| icon_d2 | 48,6 |
| knmi_harmonie_arome_europe | 44,8 |
| meteofrance_arome_france | 51,9 |
| meteofrance_seamless | 51,0 |
| meteoswiss_icon_ch1 | 50,2 |
| meteoswiss_icon_ch2 | 49,6 |

Cas notés : Pluie, réussite % 9930.

