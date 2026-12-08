from pathlib import Path
from threading import Event, Timer

from aspose.zip import ArchiveLoadOptions
from aspose.zip.rar import RarArchive, RarArchiveLoadOptions


def run():
    if not hasattr(ArchiveLoadOptions, "cancellation_token"):
        print("Cancellation is not supported by this version of Aspose.Zip.")
        return

    from aspose.zip import OperationCanceledError

    example = Path(__file__).resolve()
    root = example.parents[2]
    data_dir = root / "Data"
    output_dir = root / "Output" / example.parent.name / example.stem
    output_dir.mkdir(parents=True, exist_ok=True)

    cancellation_event = Event()
    timer = Timer(0.001, cancellation_event.set)  # Cancel soon
    timer.start()

    try:
        load_options = RarArchiveLoadOptions()
        load_options.cancellation_token = cancellation_event

        for attempt in range(1, 1001):
            try:
                with open(data_dir / "plrabn12.rar", "rb") as source:
                    with RarArchive(source, load_options) as archive:
                        archive.extract_to_directory(output_dir / "DecompressRar_out")
            except OperationCanceledError:
                print(f"Successfully cancelled RAR Archive extraction (iteration {attempt})")
                break
            else:
                print(f"Extraction completed without cancellation (iteration {attempt}, "
                      f"event.is_set()={cancellation_event.is_set()})")
        else:
            print("RAR extraction completed 1000 iterations without cancellation")
    finally:
        timer.cancel()


if __name__ == "__main__":
    run()
