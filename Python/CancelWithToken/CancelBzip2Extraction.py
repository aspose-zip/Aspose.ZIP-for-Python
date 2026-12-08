from pathlib import Path
from threading import Event, Timer

from aspose.zip import ArchiveLoadOptions
from aspose.zip.bzip2 import Bzip2Archive, Bzip2LoadOptions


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
        load_options = Bzip2LoadOptions()
        load_options.cancellation_token = cancellation_event

        for attempt in range(1, 1001):
            try:
                with Bzip2Archive(data_dir / "archive.bz2", load_options) as archive:
                    archive.extract(output_dir / "bzip2_out.bin")
            except OperationCanceledError:
                print(f"Successfully cancelled Bzip2 Archive extraction (iteration {attempt})")
                break
            else:
                print(f"Extraction completed without cancellation (iteration {attempt}, "
                      f"event.is_set()={cancellation_event.is_set()})")
        else:
            print("Bzip2 extraction completed 1000 iterations without cancellation")
    finally:
        timer.cancel()


if __name__ == "__main__":
    run()
