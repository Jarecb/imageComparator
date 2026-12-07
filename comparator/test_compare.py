import unittest
import os
from PIL import Image
import numpy as np

from comparator.compare import compare_image_to_directory, hamming_distance
from comparator.hash import compute_simhash


class TestCompareImageToDirectory(unittest.TestCase):
    empty_image_path = None
    different_image_path = None
    similar_image_path = None
    input_image_path = None
    test_dir = None

    @classmethod
    def setUpClass(cls):
        cls.test_dir = "test_directory"
        os.makedirs(cls.test_dir, exist_ok=True)

        cls.input_image_path = os.path.join(cls.test_dir, "input_image.jpg")
        Image.new("RGB", (64, 64), "blue").save(cls.input_image_path)

        cls.similar_image_path = os.path.join(cls.test_dir, "similar_image.jpg")
        cls.different_image_path = os.path.join(cls.test_dir, "different_image.jpg")
        cls.empty_image_path = os.path.join(cls.test_dir, "empty_image.jpg")

        Image.new("RGB", (64, 64), "blue").save(cls.similar_image_path)
        Image.new("RGB", (64, 64), "red").save(cls.different_image_path)
        Image.new("RGB", (64, 64), "white").save(cls.empty_image_path)

    @classmethod
    def tearDownClass(cls):
        for file in os.listdir(cls.test_dir):
            os.remove(os.path.join(cls.test_dir, file))
        os.rmdir(cls.test_dir)

    def test_compare_images(self):
        try:
            compare_image_to_directory(self.input_image_path, self.test_dir)
        except Exception as e:
            self.fail(f"compare_image_to_directory raised an exception: {e}")

    def test_hamming_distance_calculation(self):
        hash1 = compute_simhash(np.zeros((64, 64)))
        hash2 = compute_simhash(np.ones((64, 64)))

        distance = hamming_distance(hash1, hash2)
        self.assertTrue(distance > 0, "Hamming distance should be greater than zero for different images.")

    def test_empty_directory(self):
        empty_dir = os.path.join(self.test_dir, "empty_test_dir")
        os.makedirs(empty_dir, exist_ok=True)

        try:
            compare_image_to_directory(self.input_image_path, empty_dir)
        except Exception as e:
            self.fail(f"compare_image_to_directory raised an exception on an empty directory: {e}")
        finally:
            os.rmdir(empty_dir)
