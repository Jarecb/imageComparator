# Image Comparator

Image Comparator is a small Python application that compares a source image with every image file in a directory. It converts the images to grayscale, generates a 128-bit SimHash for each image, and reports the Hamming distance and estimated similarity.

This project was built to demonstrate a simple perceptual-image comparison approach without requiring a machine-learning model or external image-comparison API.

## Tech Stack

- **Python 3**
- **Pillow** for opening, resizing, and converting images
- **NumPy** for image arrays and SimHash calculations
- **bitarray** for compact 128-bit hash storage
- **unittest** for automated tests

## How It Works

1. `main.py` defines the source image and comparison directory.
2. `comparator.compare.image_to_grayscale()` opens an image, converts it to grayscale, and resizes it to `64 x 64` pixels.
3. `comparator.hash.compute_simhash()` flattens the grayscale pixel array.
4. Each pixel is converted to a SHA-256 hash and contributes a positive or negative vote to one of 128 hash-vector positions.
5. The signs of those positions become a 128-bit SimHash.
6. `hamming_distance()` compares the source hash with each directory image hash. It counts the number of different bits.
7. The similarity percentage is calculated as:

   ```text
   similarity = 1 - (Hamming distance / 128)
   ```

The application reports:

- `100%` similarity for a match
- More than `90%` similarity for a very similar image
- A lower percentage for images that are not considered similar

## Project Structure

```text
imageComparator/
|-- main.py
|-- image1.png
|-- sampleImages/
|-- comparator/
|   |-- __init__.py
|   |-- compare.py
|   |-- hash.py
|   |-- test_compare.py
|   `-- test_hash.py
`-- README.md
```

## Setup

This project includes a Windows virtual environment in `.venv`.

From a Windows terminal in the project directory, activate it:

```powershell
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, you can run the virtual environment's Python directly instead:

```powershell
.venv\Scripts\python.exe --version
```

The required packages are Pillow, NumPy, and bitarray. For an existing environment or a fresh environment, install them with:

```powershell
python -m pip install pillow numpy bitarray
```

## Run the Project

The default paths in `main.py` point to `image1.png` and the `sampleImages` directory:

```powershell
.venv\Scripts\python.exe main.py
```

To compare a different source image or directory, update these values in `main.py`:

```python
input_image_path = project_directory / "image1.png"
directory_path = project_directory / "sampleImages"
```

Both paths can be replaced with absolute paths if needed. For example:

```python
input_image_path = r"C:\Users\YourName\Pictures\source.png"
directory_path = r"C:\Users\YourName\Pictures\comparison-folder"
```

## Run the Tests

Run the test suite from the project directory:

```powershell
.venv\Scripts\python.exe -m unittest discover -v
```

The tests cover:

- Basic SimHash generation
- Identifying identical image arrays
- Identifying different image arrays
- Empty and large image arrays
- Hamming-distance calculation
- Comparing a source image to a directory
