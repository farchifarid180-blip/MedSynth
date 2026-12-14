# Dataset généré MedSynth

**Statut : archive des images générées à fournir.** Les résultats et grilles figurent dans le notebook, mais celui-ci ne contient pas l'intégralité des pixels des pools.

Structure attendue :
```
generated/
  metadata.json
  B/class_3/patches.npz
  B/class_5/patches.npz
  B/class_8/patches.npz
  C/class_3/patches.npz
  C/class_5/patches.npz
  C/class_8/patches.npz
```

Chaque fichier contient : images (N×28×28×3, uint8), labels, accepted (booléen, masque du filtre qualité). B = diffusion conditionnelle ; C = classifier-free guidance + pondération classes rares.

Les effectifs de l'exécution du notebook sont de 8 512 candidats par générateur, soit 17 024 au total. Ce sont les effectifs consignés par le notebook, pas une vérification des fichiers non encore reçus.

Pour exporter les pools corrects, exécuter la section 9 du notebook corrigé ou l'utilitaire d'export dans le même environnement Python, après génération. Ne pas fabriquer de fichiers à partir des grilles de visualisation.

Usage scientifique expérimental uniquement, non diagnostique.
