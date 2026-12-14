"""Télécharge et vérifie PathMNIST depuis la distribution officielle."""
from pathlib import Path
import hashlib
import urllib.request

URL = "https://zenodo.org/records/6496656/files/pathmnist.npz?download=1"
MD5 = "a8b06965200029087d5bd730944a56c1"
ROOT = Path(__file__).resolve().parent
DEST = ROOT / "datasets" / "original" / "pathmnist.npz"


def empreinte(path):
    h = hashlib.md5()
    with path.open("rb") as f:
        for bloc in iter(lambda: f.read(1024 * 1024), b""):
            h.update(bloc)
    return h.hexdigest()


def main():
    DEST.parent.mkdir(parents=True, exist_ok=True)
    if DEST.is_file() and empreinte(DEST) == MD5:
        print("PathMNIST déjà présent et vérifié :", DEST)
        return
    part = DEST.with_suffix(".npz.part")
    try:
        with urllib.request.urlopen(URL, timeout=120) as response, part.open("wb") as f:
            for bloc in iter(lambda: response.read(1024 * 1024), b""):
                f.write(bloc)
        if empreinte(part) != MD5:
            raise ValueError("Empreinte incorrecte ; le téléchargement est incomplet ou différent.")
        part.replace(DEST)
        print("Dataset original téléchargé et vérifié :", DEST)
    finally:
        part.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
