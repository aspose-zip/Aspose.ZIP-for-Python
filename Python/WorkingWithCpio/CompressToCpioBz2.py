from pathlib import Path

from aspose.zip.bzip2 import Bzip2Archive
from aspose.zip.cpio import CpioArchive


def run():
    example = Path(__file__).resolve()
    root = example.parents[2]
    data_dir = root / "Data"
    output_dir = root / "Output" / example.parent.name / example.stem
    output_dir.mkdir(parents=True, exist_ok=True)

    with Bzip2Archive() as bz2:
        with CpioArchive() as archive:
            archive.create_entry("alice29.txt", data_dir / "canterburycorpus" / "alice29.txt")
            archive.create_entry("lcet10.txt", data_dir / "canterburycorpus" / "lcet10.txt")

            bz2.set_source(archive)
            bz2.save(output_dir / "archive.tcpiobz2")


if __name__ == "__main__":
    run()
