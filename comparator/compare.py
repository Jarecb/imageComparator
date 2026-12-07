import os

from PIL import Image
import numpy as np

from comparator.hash import compute_simhash


def image_to_grayscale(image_path, size=(64, 64)):
    img = Image.open(image_path).convert("L")
    img = img.resize(size)
    return np.array(img)


def hamming_distance(hash1, hash2):
    return (hash1 ^ hash2).count()


def compare_image_to_directory(input_image_path, directory_path):
    input_image = image_to_grayscale(input_image_path)
    input_hash = compute_simhash(input_image)

    for file_name in os.listdir(directory_path):
        file_path = os.path.join(directory_path, file_name)

        if os.path.isfile(file_path):
            try:
                current_image = image_to_grayscale(file_path)
                current_hash = compute_simhash(current_image)

                # Calculate the Hamming distance and similarity
                distance = hamming_distance(input_hash, current_hash)
                similarity = 1 - (distance / len(input_hash))

                print(f"Comparing to {file_name}:")
                if similarity == 1:
                    print("*** Images match ***")
                elif similarity > 0.9:
                    print("* Images are very similar *")
                else:
                    print("Images are not similar")
                print(f"Hamming Distance: {distance} lower values are closer to equality")
                print(f"Similarity: {similarity * 100:.2f}%\n")

            except Exception as e:
                print(f"Error processing file {file_name}: {e}")
