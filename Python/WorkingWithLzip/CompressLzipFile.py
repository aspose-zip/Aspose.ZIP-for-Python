from pathlib import Path

from aspose.zip.lzip import LzipArchive


def run():
    example = Path(__file__).resolve()
    root = example.parents[2]
    data_dir = root / "Data"
    output_dir = root / "Output" / example.parent.name / example.stem
    output_dir.mkdir(parents=True, exist_ok=True)

    with LzipArchive() as archive:
        archive.set_source(data_dir / "canterburycorpus" / "alice29.txt")
        archive.save(output_dir / "archive.lz")

    print("Successfully Compressed a lzip file")


if __name__ == "__main__":
    run()
