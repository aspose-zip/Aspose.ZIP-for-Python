from pathlib import Path
from threading import Event, Timer
from concurrent.futures import ThreadPoolExecutor, CancelledError

from aspose.zip import ArchiveLoadOptions
from aspose.zip.sevenzip import SevenZipArchive, SevenZipLoadOptions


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

    def extract():
        load_options = SevenZipLoadOptions()
        load_options.cancellation_token = cancellation_event

        with SevenZipArchive(data_dir / "archive.7z", load_options) as archive:
            archive.extract_to_directory(output_dir / "sevenzip_out")

    timer = Timer(0.001, cancellation_event.set)
    timer.start()

    try:
        with ThreadPoolExecutor(max_workers=1) as executor:
            for attempt in range(1, 1001):
                future = executor.submit(extract)

                try:
                    future.result()
                except (OperationCanceledError, CancelledError):
                    print(f"Successfully cancelled 7z Archive extraction (iteration {attempt})")
                    break
                else:
                    print(f"Extraction completed without cancellation (iteration {attempt}, "
                          f"event.is_set()={cancellation_event.is_set()})")
            else:
                print("7z extraction completed 1000 iterations without cancellation")
    finally:
        timer.cancel()


if __name__ == "__main__":
    run()
