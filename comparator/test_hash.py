import unittest
from unittest import TestCase

import numpy as np
from bitarray import bitarray

from comparator.hash import compute_simhash


class TestComputeSimHash(unittest.TestCase):
    def test_simhash_basic(self):
        # Create a 2x2 grayscale image
        image_array = np.array([[0, 255], [128, 64]])

        simhash = compute_simhash(image_array)

        self.assertIsInstance(simhash, bitarray)
        self.assertEqual(len(simhash), 128)

    def test_simhash_identical_images(self):
        image_array1 = np.array([[100, 150], [200, 250]])
        image_array2 = np.array([[100, 150], [200, 250]])

        simhash1 = compute_simhash(image_array1)
        simhash2 = compute_simhash(image_array2)

        self.assertEqual(simhash1, simhash2)

    def test_simhash_different_images(self):
        image_array1 = np.array([[0, 0], [0, 0]])
        image_array2 = np.array([[255, 255], [255, 255]])

        simhash1 = compute_simhash(image_array1)
        simhash2 = compute_simhash(image_array2)

        self.assertNotEqual(simhash1, simhash2)

    def test_simhash_large_image(self):
        large_image = np.random.randint(0, 256, (256, 256))

        simhash = compute_simhash(large_image)

        self.assertIsInstance(simhash, bitarray)
        self.assertEqual(len(simhash), 128)

    def test_simhash_edge_case_empty_image(self):
        empty_image = np.array([])

        simhash = compute_simhash(empty_image)

        self.assertIsInstance(simhash, bitarray)
        self.assertEqual(len(simhash), 128)
