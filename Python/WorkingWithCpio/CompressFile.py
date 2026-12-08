from pathlib import Path

from aspose.zip.cpio import CpioArchive


def run():
    example = Path(__file__).resolve()
    root = example.parents[2]
    data_dir = root / "Data"
    output_dir = root / "Output" / example.parent.name / example.stem
    output_dir.mkdir(parents=True, exist_ok=True)

    with CpioArchive() as archive:
        archive.create_entries(data_dir / "canterburycorpus")
        archive.save(output_dir / "archive.cpio")

    print("Successfully Compressed cpio Files")


if __name__ == "__main__":
    run()
