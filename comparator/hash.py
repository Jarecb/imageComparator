import hashlib
import numpy as np
from bitarray import bitarray


def compute_simhash(image_array):
    """Compute a SimHash for an image array."""
    # Flatten the image array
    flattened_image = image_array.flatten()

    # Initialize a hash vector
    hash_vector = np.zeros(128)

    for pixel in flattened_image:
        # Hash each pixel with SHA-256
        pixel_hash = hashlib.sha256(str(pixel).encode('utf-8')).hexdigest()

        # Convert the hash into a binary vector truncated to 128 bits
        binary_hash = bitarray(bin(int(pixel_hash, 16))[2:].zfill(128)[:128])

        # Update the hash vector
        for i, bit in enumerate(binary_hash):
            hash_vector[i] += 1 if bit else -1

    # Generate a final hash
    # This is based on the sign of each vector element
    simhash = bitarray([1 if x > 0 else 0 for x in hash_vector])
    return simhash
