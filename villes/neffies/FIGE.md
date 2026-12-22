# Modèles figés

Test honnête : entraîné avant le 2026-04-01, noté du 2026-04-01 au 2026-10-20, comparé au meilleur modèle météo seul sur les mêmes cas. Puis réentraîné sur toute la période.

| Modèle figé | Mesure | Figé | Meilleur modèle seul | Cas testés |
|---|---|---|---|---|
| heure_condition | condition /100 | **92.7** | 90.8 (icon_d2) | 2385 |
| heure_pluie | réussite pluie % | **30.7** | 29.5 (ukmo_seamless) | 4872 |
| heure_temperature | erreur moyenne | **1.02** | 1.07 (icon_seamless) | 6353 |
| heure_vent | erreur moyenne | **0.69** | 0.83 (icon_d2) | 4869 |
| heure_rafales | erreur moyenne | **1.16** | 1.43 (icon_eu) | 4872 |
| bloc1_condition | condition /100 | **94.3** | 92.0 (meteofrance_seamless) | 406 |
| bloc1_temperature | erreur moyenne | **0.72** | 0.84 (icon_seamless) | 527 |
| bloc1_rafales | erreur moyenne | **1.14** | 1.39 (icon_eu) | 406 |
| bloc2_condition | condition /100 | **92.1** | 90.5 (gem_seamless) | 406 |
| bloc2_temperature | erreur moyenne | **0.80** | 0.93 (icon_seamless) | 527 |
| bloc2_rafales | erreur moyenne | **1.28** | 1.55 (icon_eu) | 406 |
| bloc3_condition | condition /100 | **89.3** | 85.4 (meteoswiss_icon_seamless) | 530 |
| bloc3_temperature | erreur moyenne | **0.86** | 1.03 (ecmwf_ifs025) | 527 |
| bloc3_rafales | erreur moyenne | **1.34** | 1.67 (icon_seamless) | 406 |
| bloc4_condition | condition /100 | **87.4** | 85.5 (meteoswiss_icon_seamless) | 530 |
| bloc4_temperature | erreur moyenne | **1.03** | 1.17 (ecmwf_ifs025) | 527 |
| bloc4_rafales | erreur moyenne | **1.61** | 1.90 (meteoswiss_icon_seamless) | 406 |
| bloc5_condition | condition /100 | **85.3** | 81.3 (ecmwf_aifs025_single) | 530 |
| bloc5_temperature | erreur moyenne | **1.14** | 1.47 (ecmwf_ifs025) | 527 |
| bloc5_rafales | erreur moyenne | **1.66** | 2.23 (icon_seamless) | 406 |
| bloc6_condition | condition /100 | **84.2** | 79.0 (ecmwf_aifs025_single) | 530 |
| bloc6_temperature | erreur moyenne | **1.36** | 1.80 (ecmwf_ifs025) | 527 |
| bloc6_rafales | erreur moyenne | **1.92** | 2.55 (icon_seamless) | 406 |
| bloc7_condition | condition /100 | **83.8** | 78.8 (gem_seamless) | 519 |
| bloc7_temperature | erreur moyenne | **1.56** | 2.05 (ecmwf_ifs025) | 516 |
| bloc7_rafales | erreur moyenne | **2.09** | 3.47 (gem_seamless) | 395 |
| pluie2h | réussite pluie % | **36.8** | 38.0 (meteofrance_seamless) | 14616 |
| heure_loin_temperature | erreur moyenne | **1.41** | 1.77 (ecmwf_ifs025) | 19059 |

Réentraînés seuls, avec les mesures jusqu'au 2026-12-21 (test honnête jusqu'à cette date) : heure_temperature, bloc1_temperature, bloc2_temperature, bloc3_temperature, bloc4_temperature, bloc5_temperature, bloc6_temperature, bloc7_temperature, bloc3_condition, bloc4_condition, bloc5_condition, bloc6_condition, bloc7_condition, heure_loin_temperature.
