import os
import unittest

from huffman import compress, decompress


class HuffmanTest(unittest.TestCase):
    def test_round_trip(self):
        samples = [b"", b"a", b"aaaaaaa", b"to be or not to be", "مرحبا بالعالم".encode(), os.urandom(2000)]
        for data in samples:
            self.assertEqual(decompress(compress(data)), data)

    def test_text_gets_smaller(self):
        data = b"hello huffman " * 200
        self.assertLess(len(compress(data)), len(data))


if __name__ == "__main__":
    unittest.main()
