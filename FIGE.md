# Modèles figés

Test honnête : entraîné avant le 2025-10-01, noté du 2025-10-01 au 2026-10-08, comparé au meilleur modèle météo seul sur les mêmes cas. Puis réentraîné sur toute la période.

| Modèle figé | Mesure | Figé | Meilleur modèle seul | Cas testés |
|---|---|---|---|---|
| heure_condition | condition /100 | **87.9** | 84.8 (ecmwf_ifs025) | 3697 |
| heure_pluie | réussite pluie % | **50.1** | 46.4 (icon_eu) | 10696 |
| heure_temperature | erreur moyenne | **1.01** | 1.44 (icon_eu) | 10726 |
| heure_vent | erreur moyenne | **0.65** | 0.86 (icon_eu) | 8942 |
| heure_rafales | erreur moyenne | **1.59** | 2.07 (icon_d2) | 8940 |
| bloc1_condition | condition /100 | **90.7** | 87.7 (icon_seamless) | 741 |
| bloc1_temperature | erreur moyenne | **0.86** | 1.11 (icon_seamless) | 893 |
| bloc1_rafales | erreur moyenne | **1.53** | 2.22 (icon_seamless) | 743 |
| bloc2_condition | condition /100 | **88.7** | 84.8 (ecmwf_ifs025) | 741 |
| bloc2_temperature | erreur moyenne | **0.98** | 1.22 (meteoswiss_icon_seamless) | 893 |
| bloc2_rafales | erreur moyenne | **1.67** | 2.63 (meteoswiss_icon_seamless) | 743 |
| bloc3_condition | condition /100 | **84.6** | 82.3 (meteoswiss_icon_seamless) | 889 |
| bloc3_temperature | erreur moyenne | **1.06** | 1.32 (meteoswiss_icon_seamless) | 893 |
| bloc3_rafales | erreur moyenne | **1.79** | 2.73 (meteoswiss_icon_seamless) | 743 |
| bloc4_condition | condition /100 | **81.7** | 78.1 (ecmwf_ifs025) | 889 |
| bloc4_temperature | erreur moyenne | **1.20** | 1.49 (meteoswiss_icon_seamless) | 893 |
| bloc4_rafales | erreur moyenne | **1.82** | 2.84 (meteoswiss_icon_seamless) | 743 |
| bloc5_condition | condition /100 | **78.2** | 75.1 (ecmwf_ifs025) | 889 |
| bloc5_temperature | erreur moyenne | **1.39** | 1.86 (ecmwf_ifs025) | 893 |
| bloc5_rafales | erreur moyenne | **2.02** | 3.51 (icon_seamless) | 743 |
| bloc6_condition | condition /100 | **75.2** | 71.5 (ecmwf_ifs025) | 889 |
| bloc6_temperature | erreur moyenne | **1.63** | 2.12 (ukmo_seamless) | 893 |
| bloc6_rafales | erreur moyenne | **2.04** | 3.12 (ukmo_seamless) | 743 |
| bloc7_condition | condition /100 | **73.0** | 69.7 (ecmwf_ifs025) | 878 |
| bloc7_temperature | erreur moyenne | **2.06** | 2.39 (ecmwf_ifs025) | 882 |
| bloc7_rafales | erreur moyenne | **2.26** | 4.92 (gem_seamless) | 732 |
| pluie2h | réussite pluie % | **55.8** | 51.0 (icon_d2) | 26608 |
| heure_loin_temperature | erreur moyenne | **1.48** | 2.08 (gem_seamless) | 32178 |

Réentraînés seuls, avec les mesures jusqu'au 2026-12-21 (test honnête jusqu'à cette date) : heure_pluie, heure_temperature, bloc1_temperature, bloc2_temperature, bloc3_temperature, bloc4_temperature, bloc5_temperature, bloc6_temperature, bloc7_temperature, bloc3_condition, bloc4_condition, bloc5_condition, bloc6_condition, bloc7_condition, heure_loin_temperature.
