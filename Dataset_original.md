# Dataset original : PathMNIST (28 × 28 RGB)

Téléchargement officiel : [pathmnist.npz](https://zenodo.org/records/6496656/files/pathmnist.npz?download=1)

- Source : [MedMNIST v2 / Zenodo](https://zenodo.org/records/6496656).
- Licence : CC BY 4.0 ([texte](https://creativecommons.org/licenses/by/4.0/)).
- Attribution : Jiancheng Yang et al., MedMNIST v2, Scientific Data (2023).
- Archive : environ 205,6 Mo, MD5 `a8b06965200029087d5bd730944a56c1`.
- Partitions : train 89 996, validation 10 004, test 7 180 images. Les six clés sont train_images, train_labels, val_images, val_labels, test_images, test_labels.
- Les partitions officielles sont conservées ; la réduction des classes 3, 5 et 8 appartient uniquement au train.

Le fichier original est disponible sur Zenodo. Il n'est pas dupliqué dans l'historique Git en raison de sa taille. Depuis la racine du dépôt :

```bash
python download_pathmnist.py
```

Le script récupère les octets officiels dans `datasets/original/pathmnist.npz` et vérifie leur empreinte.
