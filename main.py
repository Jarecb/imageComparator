from pathlib import Path

from comparator.compare import compare_image_to_directory


if __name__ == "__main__":
    project_directory = Path(__file__).resolve().parent
    input_image_path = project_directory / "image1.png"
    directory_path = project_directory / "sampleImages"

    compare_image_to_directory(str(input_image_path), str(directory_path))
