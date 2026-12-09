import unittest
from main import parse_fasta, analyze

class FastaTests(unittest.TestCase):
    def test_multiline_and_gc(self):
        r = analyze(parse_fasta(">seq1 description\nACG\nTN\n"))
        self.assertEqual(r["total_bases"], 5)
        self.assertEqual(r["records"][0]["gc_percent"], 40.0)
        self.assertTrue(r["valid"])

    def test_duplicate_ids(self):
        r = analyze(parse_fasta(">x\nAC\n>x\nGT\n"))
        self.assertTrue(r["records"][1]["duplicate_id"])
        self.assertFalse(r["valid"])

    def test_data_before_header(self):
        with self.assertRaises(ValueError):
            parse_fasta("ACGT")

    def test_empty_header(self):
        with self.assertRaises(ValueError):
            parse_fasta(">\nAC")

if __name__ == "__main__":
    unittest.main()
