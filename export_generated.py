"""À exécuter dans la session du notebook après création de pools et meta.

Exemple : %run -i export_generated.py
"""
from pathlib import Path
import json
import numpy as np
import zipfile


def exporter(pools, meta, destination):
    root = Path(destination)
    root.mkdir(parents=True, exist_ok=True)
    for nom, (Xp, yp, okp) in pools.items():
        for classe in (3, 5, 8):
            masque = yp == classe
            images = Xp[masque].detach().cpu().numpy()
            if images.dtype != np.uint8:
                raise ValueError("Les sorties de ddim_sample doivent déjà être en uint8 [0,255].")
            dossier = root / nom / f"class_{classe}"
            dossier.mkdir(parents=True, exist_ok=True)
            np.savez_compressed(dossier / "patches.npz", images=images,
                                labels=yp[masque].detach().cpu().numpy().astype(np.int64),
                                accepted=okp[masque].detach().cpu().numpy().astype(bool))
    (root / "metadata.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    archive = root.parent / "MedSynth_dataset_genere.zip"
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as z:
        for file in sorted(root.rglob("*")):
            if file.is_file():
                z.write(file, file.relative_to(root))
    print("Archive : ", archive)
    return archive


if __name__ == "__main__":
    if "pools" not in globals() or "meta" not in globals():
        raise RuntimeError("Exécutez la section 9 du notebook dans la même session avant l'export.")
    archive = exporter(pools, meta, Path(PROJECT) / "samples")
    try:
        from google.colab import files
        files.download(str(archive))
    except ImportError:
        pass
