'''
1. Put this grading program in a folder with your programs (p1.py ... p10.py) and data files (data.txt, data.json, data.csv).
2. Run this grading program.
3. Read your test results from results.txt file.
'''

import sys
import unittest


class Test(unittest.TestCase):
    def test_p1(self):
        import p1
        # Examples from the task
        self.assertEqual(p1.f("AJ972", "AQT72"), False)
        self.assertEqual(p1.f("9532", "K8"), True)
        # Critical edge cases: equal totals (>= condition), empty hands, single card comparison (2 vs A)
        self.assertEqual(p1.f("T9", "A9"), True)
        self.assertEqual(p1.f("", ""), True)
        self.assertEqual(p1.f("2", "A"), False)

    def test_p2(self):
        import p2
        # Example from the task
        self.assertEqual(p2.f([7, 7, 7, 7, 7, 5, 7, 7]), 5)
        # Critical edge cases: minimum length (3 elements), negative numbers, zero and one
        self.assertEqual(p2.f([10, 20, 10]), 20)
        self.assertEqual(p2.f([-1, -1, -5, -1]), -5)
        self.assertEqual(p2.f([0, 0, 1]), 1)

    def test_p3(self):
        import p3
        # Examples from the task
        self.assertEqual(p3.f([[3, 7, 2], [4, 2, 5], [5, 2, 1]]), True)
        self.assertEqual(p3.f([[3, 7, 2], [4, 2, 5], [9, 2, 1]]), False)
        # Critical edge cases: 1x1 matrix, negative values balancing sums, all-zero matrix
        self.assertEqual(p3.f([[5]]), True)
        self.assertEqual(p3.f([[-2, 2], [2, -2]]), True)
        self.assertEqual(p3.f([[0, 0], [0, 0]]), True)

    def test_p4(self):
        import p4
        # Example from the task
        self.assertEqual(p4.f({"math": [3, 4, 4], "geo": [5, 4, 4, 4], "comp": [5, 4]}), "comp")
        # Critical edge cases: single subject/grade, fractional average differences, minimum grade
        self.assertEqual(p4.f({"only": [2]}), "only")
        self.assertEqual(p4.f({"a": [3, 4], "b": [3, 3, 4]}), "a")
        self.assertEqual(p4.f({"low": [1, 1], "mid": [1, 2]}), "mid")

    def test_p5(self):
        import p5
        # Example from the task (for data.txt)
        self.assertEqual(p5.f("w", "d"), 351)
        # Critical edge cases: no matches (0), rare letter pairs, high-frequency letter pair
        self.assertEqual(p5.f("z", "z"), 0)
        self.assertEqual(p5.f("q", "x"), 0)
        self.assertEqual(p5.f("a", "a"), 960)

    def test_p6(self):
        import p6
        # Example from the task (for data.json)
        self.assertEqual(p6.f(21, "statistics", 4), 6)
        # Critical edge cases: age above maximum (0), high age + high average threshold, minimum age + low threshold
        self.assertEqual(p6.f(26, "statistics", 4), 0)
        self.assertEqual(p6.f(25, "programming", 4.5), 1)
        self.assertEqual(p6.f(18, "mathematics", 1.0), 100)

    def test_p7(self):
        import p7
        # Example from the task
        self.assertEqual(p7.f(["uek", "water_7_x", "anna.may", "a_b_c_d_e_f"]), 2)
        # Critical edge cases: length boundaries (3, 4, 12, 13), uppercase/disallowed chars, empty list
        self.assertEqual(p7.f(["abc", "abcd", "123456789012", "1234567890123"]), 2)
        self.assertEqual(p7.f(["User_1", "user-1", "user 1", "____"]), 1)
        self.assertEqual(p7.f([]), 0)

    def test_p8(self):
        import p8
        # Examples from the task
        self.assertEqual(p8.f("2 3 +"), 5)
        self.assertEqual(p8.f("2 6 + 4 5 - +"), 7)
        self.assertEqual(p8.f("11 7 + 15 - 14 +"), 17)
        # Critical edge cases: negative subtraction result, single zero operand, chained subtraction
        self.assertEqual(p8.f("3 10 -"), -7)
        self.assertEqual(p8.f("0"), 0)
        self.assertEqual(p8.f("10 3 - 7 -"), 0)

    def test_p9(self):
        import p9
        # Examples from the task (for data.csv)
        self.assertEqual(p9.f(9200), 47)
        self.assertEqual(p9.f(11640), 36)
        # Critical edge cases: threshold above max salary (0), threshold 0, exact boundary value
        self.assertEqual(p9.f(20000), 0)
        self.assertEqual(p9.f(0), 100)
        self.assertEqual(p9.f(1510), 100)

    def test_p10(self):
        import p10
        # Examples from the task
        self.assertEqual(p10.f([[7, 8], [5, 3], [9, 4]]), True)
        self.assertEqual(p10.f([[7, 8, 5, 3], [9, 4, 2, 6]]), False)
        # Critical edge cases: minimum at (0, 0), 1x1 array, minimum at row 1 col 0
        self.assertEqual(p10.f([[-10, 0], [5, 2]]), True)
        self.assertEqual(p10.f([[42]]), True)
        self.assertEqual(p10.f([[10, 20], [-5, 1]]), False)


if __name__ == '__main__':
    sys.stderr = open('results.txt', 'w', encoding="utf-8")
    unittest.main(verbosity=2)
