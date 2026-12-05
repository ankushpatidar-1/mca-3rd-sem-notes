import sys
from pathlib import Path


def copy_file(source, destination):
    source = Path(source)
    destination = Path(destination)
    if source.resolve() == destination.resolve():
        raise ValueError("Choose a different destination")
    if destination.exists() and source.samefile(destination):
        raise ValueError("Choose a different destination")
    with open(source, "rb") as reader:
        with open(destination, "wb") as writer:
            while True:
                block = reader.read(4096)
                if not block:
                    break
                writer.write(block)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python3 copy_file.py source destination")
    else:
        try:
            copy_file(sys.argv[1], sys.argv[2])
            print("File copied")
        except (OSError, ValueError) as error:
            print("Copy failed:", error)
