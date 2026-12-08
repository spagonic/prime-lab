import unittest
from src.primes import generate_prime, is_probable_prime


class TestPrimes(unittest.TestCase):
    def test_known_values(self) -> None:
        self.assertTrue(is_probable_prime(104729))
        self.assertFalse(is_probable_prime(104730))

    def test_generate_128_bit_prime(self) -> None:
        p = generate_prime(128)
        self.assertGreaterEqual(p.bit_length(), 128)
        self.assertTrue(is_probable_prime(p))

    def test_next_prime(self) -> None:
        from src.primes import next_prime
        self.assertEqual(next_prime(104729), 104743)

