# MedSynth — Synthèse de tissus histologiques par diffusion

Projet académique, EMSI Marrakech, 5IADATA.

## Objectif

Étudier l'intérêt d'images de tissus histologiques synthétiques (DDPM) pour améliorer la classification de classes sous-représentées de PathMNIST. Les classes 3, 5 et 8 sont réduites à 5 %. Trois stratégies de diffusion et deux ratios d'augmentation sont comparés sur les partitions officielles, en utilisant le test uniquement pour l'évaluation.

## Livrables

- [Notebook exécuté](MedSynth_Execution_Analyse_Finale.ipynb) : préparation, entraînement, génération, filtrage qualité, comparaison et analyse.
- [Rapport de projet](Rapport_MedSynth.pdf).
- [Article au format IEEE](MedSynth_IEEE_Article.pdf).
- [Dataset original — PathMNIST](Dataset_original.md) : source officielle et script de téléchargement avec contrôle d'intégrité.
- [Dataset généré](Dataset_genere.md) : instructions et organisation des patchs B/C.

## Reproduire

1. Ouvrir le notebook dans Google Colab, activer un GPU.
2. Le notebook installe MedMNIST, télécharge PathMNIST et exécute la pipeline. Pour récupérer séparément le fichier original, lancer `python download_pathmnist.py`.
3. Les pools synthétiques sont générés pendant la section 9. L'utilitaire `export_generated.py` permet de les exporter depuis une session contenant les variables de cette section, sans réappliquer une conversion à des pixels déjà uint8.

Les images sont expérimentales et ne constituent pas des outils de diagnostic médical. Les résultats conservés dans les sorties du notebook proviennent de l'exécution fournie ; ils n'ont pas été recalculés lors de la préparation du dépôt.

## Attribution des données

MedMNIST v2 — Yang et al., *MedMNIST v2 - A large-scale lightweight benchmark for 2D and 3D biomedical image classification*, Scientific Data (2023).
Dépôt officiel : https://zenodo.org/records/6496656 — licence des données PathMNIST : CC BY 4.0. Le code et les documents du projet n'acquièrent pas automatiquement la licence du dataset.

## Aperçus de l’exécution

Les grilles suivantes sont extraites sans modification des sorties du notebook remis par l’équipe ; elles ne remplacent pas les archives complètes : [réels réduits](Apercu_Originaux.png), [générateur B](Apercu_B_Conditionnel.png), [générateur C, guidance 2](Apercu_C_CFG2.png).

## Téléchargement du dataset original

[**Télécharger pathmnist.npz (205,6 Mo)**](https://github.com/farchifarid180-blip/MedSynth/releases/download/v1.0-data/pathmnist.npz) — archive officielle complète, empreinte MD5 vérifiée. [Voir la release](https://github.com/farchifarid180-blip/MedSynth/releases/tag/v1.0-data).

Les grilles du dataset généré sont présentes ; l’archive complète des pools B/C devra être ajoutée dès réception des fichiers NPZ de l’exécution.
