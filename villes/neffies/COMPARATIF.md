# GRESIL en direct contre chaque modèle météo — Néffiès

Prévisions de GRESIL réellement publiées (journal de production, 1490 enregistrements du 21/10/2026 17 h UTC au 22/12/2026 18 h UTC), comparées à ce que chaque modèle météo annonçait avec la même avance (Open-Meteo Previous Runs) et à la station PEZENAS-TOURBES (dernière mesure : 22/12/2026 04 h UTC ; ciel : satellite). Tous notés sur les mêmes cas. Rien n'est rejoué pour GRESIL.

## Résumé

« Meilleur modèle seul » = le meilleur des modèles sur cette ligne, choisi après coup (avantage aux modèles). Écart : positif = GRESIL meilleur ; entre crochets, intervalle à 90 % par tirage de jours entiers. « Bat » = nombre de modèles que GRESIL dépasse.

| Échéance | Variable | GRESIL | Meilleur modèle seul | Écart [90 %] | Bat | Cas | Verdict |
|---|---|---|---|---|---|---|---|
| Veille, heure par heure | Ciel /100 | 82,0 | 81,3 (icon_d2) | +0,7 [-2,2 ; 3,3] | 14/14 | 439 (60 j) | pas de différence sûre |
| Veille, heure par heure | Pluie, réussite % | 21,5 | 32,9 (icon_eu) | −11,4 [-22,2 ; -1,6] | 1/14 | 1446 (62 j), 74 avec pluie | GRESIL moins bon |
| Veille, heure par heure | Température, erreur °C | 1,24 | 1,07 (icon_eu) | −0,17 [-0,27 ; -0,08] | 5/14 | 1446 (62 j) | GRESIL moins bon |
| Veille, heure par heure | Vent, erreur m/s | 0,86 | 1,00 (icon_d2) | +0,14 [0,08 ; 0,20] | 14/14 | 1446 (62 j) | GRESIL meilleur |
| Veille, heure par heure | Rafales, erreur m/s | 1,36 | 1,62 (meteofrance_seamless) | +0,26 [0,17 ; 0,35] | 12/12 | 1446 (62 j) | GRESIL meilleur |
| Demi-journées J+1 | Ciel /100 | 83,7 | 82,1 (icon_eu) | +1,6 [-2,3 ; 5,5] | 9/9 | 120 (60 j) | pas de différence sûre |
| Demi-journées J+1 | Température, erreur °C | 0,78 | 0,84 (meteoswiss_icon_seamless) | +0,05 [-0,06 ; 0,18] | 9/9 | 120 (60 j) | pas de différence sûre |
| Demi-journées J+2 | Ciel /100 | 79,7 | 78,9 (ecmwf_ifs025) | +0,8 [-3,7 ; 5,8] | 9/9 | 118 (59 j) | pas de différence sûre |
| Demi-journées J+2 | Température, erreur °C | 0,86 | 0,90 (meteoswiss_icon_seamless) | +0,04 [-0,10 ; 0,18] | 9/9 | 118 (59 j) | pas de différence sûre |
| Demi-journées J+3 | Ciel /100 | 78,5 | 74,6 (ecmwf_ifs025) | +4,0 [-1,5 ; 9,8] | 9/9 | 116 (58 j) | pas de différence sûre |
| Demi-journées J+3 | Température, erreur °C | 0,97 | 1,03 (icon_seamless) | +0,06 [-0,13 ; 0,25] | 9/9 | 116 (58 j) | pas de différence sûre |
| Demi-journées J+4 | Ciel /100 | 73,9 | 76,8 (meteoswiss_icon_seamless) | −3,0 [-9,0 ; 3,2] | 7/8 | 114 (57 j) | pas de différence sûre |
| Demi-journées J+4 | Température, erreur °C | 1,24 | 1,13 (meteoswiss_icon_seamless) | −0,12 [-0,32 ; 0,08] | 4/8 | 114 (57 j) | pas de différence sûre |
| Demi-journées J+5 | Ciel /100 | 73,0 | 71,3 (ecmwf_ifs025) | +1,7 [-4,7 ; 8,1] | 6/6 | 112 (56 j) | pas de différence sûre |
| Demi-journées J+5 | Température, erreur °C | 1,22 | 1,39 (ecmwf_ifs025) | +0,17 [-0,09 ; 0,41] | 6/6 | 112 (56 j) | pas de différence sûre |
| Demi-journées J+6 | Ciel /100 | 69,9 | 70,5 (ecmwf_aifs025_single) | −0,5 [-7,6 ; 6,6] | 5/6 | 110 (55 j) | pas de différence sûre |
| Demi-journées J+6 | Température, erreur °C | 1,52 | 1,50 (ecmwf_aifs025_single) | −0,02 [-0,26 ; 0,23] | 5/6 | 110 (55 j) | pas de différence sûre |
| Demi-journées J+7 | Ciel /100 | 71,3 | 62,8 (gem_seamless) | +8,5 [1,6 ; 15,3] | 4/4 | 108 (54 j) | GRESIL meilleur |
| Demi-journées J+7 | Température, erreur °C | 1,63 | 1,62 (ecmwf_aifs025_single) | −0,01 [-0,24 ; 0,22] | 3/4 | 108 (54 j) | pas de différence sûre |
| 2 prochaines heures | Pluie, réussite % | 35,0 | 31,9 (meteofrance_arome_france) | +3,1 [-4,2 ; 9,3] | 8/8 | 8553 (63 j), 282 avec pluie | pas de différence sûre |

Ciel = soleil / mitigé / couvert / pluie, de jour seulement, crédit partiel entre catégories voisines. Réussite pluie = cas de pluie bien annoncés / (bien annoncés + manqués + fausses alertes) ; pluie = au moins 0.2 mm dans l'heure, 0.05 mm par tranche de 20 min.

## Contre quatre modèles connus, un par un

Météo-France (meteofrance_seamless), ECMWF IFS (européen), ICON (allemand, icon_seamless), GFS (américain). Mêmes cas que le résumé, même lecture de l'écart.

| Échéance | Variable | Modèle | GRESIL | Modèle | Écart [90 %] | Verdict |
|---|---|---|---|---|---|---|
| Veille, heure par heure | Ciel /100 | meteofrance_seamless | 82,0 | 77,7 | +4,3 [0,7 ; 7,7] | GRESIL meilleur |
| Veille, heure par heure | Ciel /100 | ecmwf_ifs025 | 82,0 | 81,1 | +0,9 [-3,4 ; 5,2] | pas de différence sûre |
| Veille, heure par heure | Ciel /100 | icon_seamless | 82,0 | 81,3 | +0,7 [-2,2 ; 3,3] | pas de différence sûre |
| Veille, heure par heure | Ciel /100 | gfs_seamless | 82,0 | 80,0 | +2,0 [-2,0 ; 5,9] | pas de différence sûre |
| Veille, heure par heure | Pluie, réussite % | meteofrance_seamless | 21,5 | 32,0 | −10,4 [-17,3 ; -3,0] | GRESIL moins bon |
| Veille, heure par heure | Pluie, réussite % | ecmwf_ifs025 | 21,5 | 25,0 | −3,5 [-15,0 ; 6,6] | pas de différence sûre |
| Veille, heure par heure | Pluie, réussite % | icon_seamless | 21,5 | 29,1 | −7,6 [-15,3 ; -0,8] | GRESIL moins bon |
| Veille, heure par heure | Pluie, réussite % | gfs_seamless | 21,5 | 26,1 | −4,5 [-16,7 ; 5,9] | pas de différence sûre |
| Veille, heure par heure | Température, erreur °C | meteofrance_seamless | 1,24 | 1,19 | −0,05 [-0,13 ; 0,03] | pas de différence sûre |
| Veille, heure par heure | Température, erreur °C | ecmwf_ifs025 | 1,24 | 1,18 | −0,07 [-0,17 ; 0,04] | pas de différence sûre |
| Veille, heure par heure | Température, erreur °C | icon_seamless | 1,24 | 1,09 | −0,16 [-0,25 ; -0,07] | GRESIL moins bon |
| Veille, heure par heure | Température, erreur °C | gfs_seamless | 1,24 | 1,32 | +0,08 [-0,03 ; 0,19] | pas de différence sûre |
| Veille, heure par heure | Vent, erreur m/s | meteofrance_seamless | 0,86 | 1,07 | +0,21 [0,16 ; 0,26] | GRESIL meilleur |
| Veille, heure par heure | Vent, erreur m/s | ecmwf_ifs025 | 0,86 | 1,17 | +0,31 [0,24 ; 0,38] | GRESIL meilleur |
| Veille, heure par heure | Vent, erreur m/s | icon_seamless | 0,86 | 1,00 | +0,14 [0,08 ; 0,20] | GRESIL meilleur |
| Veille, heure par heure | Vent, erreur m/s | gfs_seamless | 0,86 | 1,67 | +0,81 [0,69 ; 0,94] | GRESIL meilleur |
| Veille, heure par heure | Rafales, erreur m/s | meteofrance_seamless | 1,36 | 1,62 | +0,26 [0,17 ; 0,35] | GRESIL meilleur |
| Veille, heure par heure | Rafales, erreur m/s | icon_seamless | 1,36 | 2,13 | +0,77 [0,61 ; 0,96] | GRESIL meilleur |
| Veille, heure par heure | Rafales, erreur m/s | gfs_seamless | 1,36 | 2,21 | +0,85 [0,70 ; 1,00] | GRESIL meilleur |
| Demi-journées J+1 | Ciel /100 | meteofrance_seamless | 83,7 | 78,6 | +5,1 [1,0 ; 9,2] | GRESIL meilleur |
| Demi-journées J+1 | Ciel /100 | ecmwf_ifs025 | 83,7 | 80,9 | +2,8 [-1,1 ; 6,9] | pas de différence sûre |
| Demi-journées J+1 | Ciel /100 | icon_seamless | 83,7 | 79,9 | +3,8 [-0,5 ; 7,9] | pas de différence sûre |
| Demi-journées J+1 | Ciel /100 | gfs_seamless | 83,7 | 78,7 | +5,0 [-0,4 ; 10,4] | pas de différence sûre |
| Demi-journées J+1 | Température, erreur °C | meteofrance_seamless | 0,78 | 1,11 | +0,33 [0,17 ; 0,49] | GRESIL meilleur |
| Demi-journées J+1 | Température, erreur °C | ecmwf_ifs025 | 0,78 | 1,07 | +0,29 [0,13 ; 0,46] | GRESIL meilleur |
| Demi-journées J+1 | Température, erreur °C | icon_seamless | 0,78 | 0,99 | +0,21 [0,05 ; 0,36] | GRESIL meilleur |
| Demi-journées J+1 | Température, erreur °C | gfs_seamless | 0,78 | 1,13 | +0,35 [0,21 ; 0,50] | GRESIL meilleur |
| Demi-journées J+3 | Ciel /100 | meteofrance_seamless | 78,5 | 72,8 | +5,7 [0,7 ; 10,8] | GRESIL meilleur |
| Demi-journées J+3 | Ciel /100 | ecmwf_ifs025 | 78,5 | 74,6 | +4,0 [-1,5 ; 9,8] | pas de différence sûre |
| Demi-journées J+3 | Ciel /100 | icon_seamless | 78,5 | 71,3 | +7,2 [1,6 ; 12,4] | GRESIL meilleur |
| Demi-journées J+3 | Ciel /100 | gfs_seamless | 78,5 | 66,6 | +12,0 [6,3 ; 18,0] | GRESIL meilleur |
| Demi-journées J+3 | Température, erreur °C | meteofrance_seamless | 0,97 | 1,39 | +0,42 [0,17 ; 0,66] | GRESIL meilleur |
| Demi-journées J+3 | Température, erreur °C | ecmwf_ifs025 | 0,97 | 1,18 | +0,21 [0,03 ; 0,39] | GRESIL meilleur |
| Demi-journées J+3 | Température, erreur °C | icon_seamless | 0,97 | 1,03 | +0,06 [-0,13 ; 0,25] | pas de différence sûre |
| Demi-journées J+3 | Température, erreur °C | gfs_seamless | 0,97 | 1,33 | +0,36 [0,18 ; 0,55] | GRESIL meilleur |
| Demi-journées J+5 | Ciel /100 | ecmwf_ifs025 | 73,0 | 71,3 | +1,7 [-4,7 ; 8,1] | pas de différence sûre |
| Demi-journées J+5 | Ciel /100 | icon_seamless | 73,0 | 62,6 | +10,4 [3,7 ; 17,1] | GRESIL meilleur |
| Demi-journées J+5 | Ciel /100 | gfs_seamless | 73,0 | 63,3 | +9,7 [1,8 ; 17,2] | GRESIL meilleur |
| Demi-journées J+5 | Température, erreur °C | ecmwf_ifs025 | 1,22 | 1,39 | +0,17 [-0,09 ; 0,41] | pas de différence sûre |
| Demi-journées J+5 | Température, erreur °C | icon_seamless | 1,22 | 1,41 | +0,19 [-0,08 ; 0,47] | pas de différence sûre |
| Demi-journées J+5 | Température, erreur °C | gfs_seamless | 1,22 | 1,61 | +0,39 [0,14 ; 0,65] | GRESIL meilleur |
| Demi-journées J+7 | Ciel /100 | ecmwf_ifs025 | 71,3 | 57,3 | +14,0 [6,5 ; 21,6] | GRESIL meilleur |
| Demi-journées J+7 | Ciel /100 | gfs_seamless | 71,3 | 62,1 | +9,2 [2,0 ; 15,9] | GRESIL meilleur |
| Demi-journées J+7 | Température, erreur °C | ecmwf_ifs025 | 1,63 | 2,13 | +0,50 [0,25 ; 0,78] | GRESIL meilleur |
| Demi-journées J+7 | Température, erreur °C | gfs_seamless | 1,63 | 2,29 | +0,66 [0,37 ; 0,97] | GRESIL meilleur |
| 2 prochaines heures | Pluie, réussite % | meteofrance_seamless | 35,0 | 30,4 | +4,6 [-5,2 ; 11,4] | pas de différence sûre |
| 2 prochaines heures | Pluie, réussite % | ecmwf_ifs025 | 35,0 | 20,0 | +15,0 [3,3 ; 22,2] | GRESIL meilleur |
| 2 prochaines heures | Pluie, réussite % | meteofrance_arome_france | 35,0 | 31,9 | +3,1 [-4,2 ; 9,3] | pas de différence sûre |
| 2 prochaines heures | Pluie, réussite % | icon_d2 | 35,0 | 24,7 | +10,3 [-4,3 ; 21,1] | pas de différence sûre |

## Veille pour le lendemain, heure par heure : tous les modèles

| Source | Ciel /100 | Pluie, réussite % | Température, erreur °C | Vent, erreur m/s | Rafales, erreur m/s |
|---|---|---|---|---|---|
| GRESIL | **82,0** | 21,5 | 1,24 | **0,86** | **1,36** |
| ecmwf_aifs025_single | 79,9 | 21,0 | 1,29 | 1,32 | - |
| ecmwf_ifs025 | 81,1 | 25,0 | 1,18 | 1,17 | - |
| gem_seamless | 72,9 | 22,8 | 1,50 | 1,21 | 2,26 |
| gfs_seamless | 80,0 | 26,1 | 1,32 | 1,67 | 2,21 |
| icon_d2 | 81,3 | 29,1 | 1,09 | 1,00 | 2,13 |
| icon_eu | 78,2 | **32,9** | **1,07** | 1,00 | 1,96 |
| icon_seamless | 81,3 | 29,1 | 1,09 | 1,00 | 2,13 |
| knmi_harmonie_arome_europe | 75,9 | 26,5 | 1,36 | 1,14 | 1,90 |
| meteofrance_arome_france | 77,7 | 31,0 | 1,16 | 1,05 | 1,64 |
| meteofrance_arpege_europe | 78,4 | 29,7 | 1,41 | 1,42 | 1,83 |
| meteofrance_seamless | 77,7 | 32,0 | 1,19 | 1,07 | 1,62 |
| meteoswiss_icon_ch2 | 79,3 | 27,8 | 1,14 | 1,05 | 1,78 |
| meteoswiss_icon_seamless | 79,3 | 27,8 | 1,14 | 1,05 | 1,78 |
| ukmo_seamless | 78,8 | 26,7 | 1,21 | 1,04 | 1,85 |

Cas notés : Ciel /100 439 ; Pluie, réussite % 1446 ; Température, erreur °C 1446 ; Vent, erreur m/s 1446 ; Rafales, erreur m/s 1446.
Écartés faute de données sur la période (au moins une variable) : ecmwf_aifs025_single, ecmwf_ifs025.

## Demi-journées J+1 : tous les modèles

| Source | Ciel /100 | Température, erreur °C |
|---|---|---|
| GRESIL | **83,7** | **0,78** |
| ecmwf_aifs025_single | 74,0 | 1,16 |
| ecmwf_ifs025 | 80,9 | 1,07 |
| gem_seamless | 71,2 | 1,52 |
| gfs_seamless | 78,7 | 1,13 |
| icon_eu | 82,1 | 1,00 |
| icon_seamless | 79,9 | 0,99 |
| meteofrance_seamless | 78,6 | 1,11 |
| meteoswiss_icon_seamless | 79,1 | 0,84 |
| ukmo_seamless | 77,3 | 1,05 |

Cas notés : Ciel /100 120 ; Température, erreur °C 120.

## Demi-journées J+2 : tous les modèles

| Source | Ciel /100 | Température, erreur °C |
|---|---|---|
| GRESIL | **79,7** | **0,86** |
| ecmwf_aifs025_single | 74,4 | 1,21 |
| ecmwf_ifs025 | 78,9 | 1,12 |
| gem_seamless | 72,6 | 1,64 |
| gfs_seamless | 68,8 | 1,27 |
| icon_eu | 74,5 | 0,95 |
| icon_seamless | 74,5 | 0,95 |
| meteofrance_seamless | 76,2 | 1,39 |
| meteoswiss_icon_seamless | 76,8 | 0,90 |
| ukmo_seamless | 70,9 | 1,06 |

Cas notés : Ciel /100 118 ; Température, erreur °C 118.

## Demi-journées J+3 : tous les modèles

| Source | Ciel /100 | Température, erreur °C |
|---|---|---|
| GRESIL | **78,5** | **0,97** |
| ecmwf_aifs025_single | 74,0 | 1,28 |
| ecmwf_ifs025 | 74,6 | 1,18 |
| gem_seamless | 70,5 | 1,68 |
| gfs_seamless | 66,6 | 1,33 |
| icon_eu | 71,3 | 1,03 |
| icon_seamless | 71,3 | 1,03 |
| meteofrance_seamless | 72,8 | 1,39 |
| meteoswiss_icon_seamless | 74,0 | 1,10 |
| ukmo_seamless | 66,4 | 1,09 |

Cas notés : Ciel /100 116 ; Température, erreur °C 116.

## Demi-journées J+4 : tous les modèles

| Source | Ciel /100 | Température, erreur °C |
|---|---|---|
| GRESIL | 73,9 | 1,24 |
| ecmwf_aifs025_single | 73,1 | 1,41 |
| ecmwf_ifs025 | 69,2 | 1,30 |
| gem_seamless | 66,0 | 1,69 |
| gfs_seamless | 63,5 | 1,56 |
| icon_eu | 66,0 | 1,22 |
| icon_seamless | 66,0 | 1,22 |
| meteoswiss_icon_seamless | **76,8** | **1,13** |
| ukmo_seamless | 61,1 | 1,21 |

Cas notés : Ciel /100 114 ; Température, erreur °C 114.
Écartés faute de données sur la période (au moins une variable) : meteofrance_seamless.

## Demi-journées J+5 : tous les modèles

| Source | Ciel /100 | Température, erreur °C |
|---|---|---|
| GRESIL | **73,0** | **1,22** |
| ecmwf_aifs025_single | 69,5 | 1,40 |
| ecmwf_ifs025 | 71,3 | 1,39 |
| gem_seamless | 64,3 | 1,91 |
| gfs_seamless | 63,3 | 1,61 |
| icon_seamless | 62,6 | 1,41 |
| ukmo_seamless | 65,5 | 1,52 |

Cas notés : Ciel /100 112 ; Température, erreur °C 112.
Écartés faute de données sur la période (au moins une variable) : icon_eu, meteofrance_seamless, meteoswiss_icon_seamless.

## Demi-journées J+6 : tous les modèles

| Source | Ciel /100 | Température, erreur °C |
|---|---|---|
| GRESIL | 69,9 | 1,52 |
| ecmwf_aifs025_single | **70,5** | **1,50** |
| ecmwf_ifs025 | 63,5 | 1,84 |
| gem_seamless | 64,5 | 1,99 |
| gfs_seamless | 64,2 | 2,03 |
| icon_seamless | 62,0 | 1,66 |
| ukmo_seamless | 58,5 | 1,77 |

Cas notés : Ciel /100 110 ; Température, erreur °C 110.
Écartés faute de données sur la période (au moins une variable) : icon_eu, meteofrance_seamless, meteoswiss_icon_seamless.

## Demi-journées J+7 : tous les modèles

| Source | Ciel /100 | Température, erreur °C |
|---|---|---|
| GRESIL | **71,3** | 1,63 |
| ecmwf_aifs025_single | 61,5 | **1,62** |
| ecmwf_ifs025 | 57,3 | 2,13 |
| gem_seamless | 62,8 | 2,10 |
| gfs_seamless | 62,1 | 2,29 |

Cas notés : Ciel /100 108 ; Température, erreur °C 108.
Écartés faute de données sur la période (au moins une variable) : icon_eu, icon_seamless, meteofrance_seamless, meteoswiss_icon_seamless, ukmo_seamless.

## Pluie dans les 2 heures (tranches de 20 min) : toutes les sources

| Source | Pluie, réussite % |
|---|---|
| GRESIL | **35,0** |
| dmi_harmonie_arome_europe | 27,5 |
| ecmwf_ifs025 | 20,0 |
| icon_d2 | 24,7 |
| knmi_harmonie_arome_europe | 27,4 |
| meteofrance_arome_france | 31,9 |
| meteofrance_seamless | 30,4 |
| meteoswiss_icon_ch1 | 29,3 |
| meteoswiss_icon_ch2 | 29,9 |

Cas notés : Pluie, réussite % 8553.

