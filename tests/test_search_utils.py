from project_search.search_utils import binary_search
import unittest


class SearchTest(unittest.TestCase):

    # 1. กรณีพื้นฐาน (Base Cases & Edge Cases)
    def test_empty_list(self):
        """ทดสอบส่ง List ว่างเข้าไป (left > right ตั้งแต่เริ่ม)"""
        self.assertIsNone(binary_search([], 5))

    def test_single_element_found(self):
        """ทดสอบ List ที่มีสมาชิกตัวเดียว และหาเจอ"""
        self.assertEqual(binary_search([5], 5), 0)

    def test_single_element_not_found(self):
        """ทดสอบ List ที่มีสมาชิกตัวเดียว แต่หาไม่เจอ"""
        self.assertIsNone(binary_search([5], 10))

    # 2. กรณีหาเจอในตำแหน่งต่างๆ (Happy Paths)
    def test_target_at_first_position(self):
        """ทดสอบกรณีเป้าหมายอยู่ตัวแรกสุด (ขอบซ้าย)"""
        self.assertEqual(binary_search([1, 3, 5, 7, 9], 1), 0)

    def test_target_at_last_position(self):
        """ทดสอบกรณีเป้าหมายอยู่ตัวสุดท้าย (ขอบขวา)"""
        self.assertEqual(binary_search([1, 3, 5, 7, 9], 9), 4)

    def test_target_in_middle(self):
        """ทดสอบกรณีเป้าหมายอยู่ตรงกลางพอดี"""
        self.assertEqual(binary_search([1, 3, 5, 7, 9], 5), 2)

    # 3. กรณีความยาวของ List เป็นเลขคู่และคี่ (Even/Odd Lengths)
    def test_even_length_list(self):
        """ทดสอบความยาว List เป็นเลขคู่ (การปัดเศษของ // 2 จะทำงานถูกต้อง)"""
        self.assertEqual(binary_search([1, 2, 3, 4], 2), 1)  # ค่อนไปทางซ้าย
        self.assertEqual(binary_search([1, 2, 3, 4], 3), 2)  # ค่อนไปทางขวา

    # 4. กรณีหาไม่เจอในรูปแบบต่างๆ (Not Found Variations)
    def test_target_missing_smaller_than_all(self):
        """ทดสอบหาค่าที่น้อยกว่าทุกตัวใน List"""
        self.assertIsNone(binary_search([2, 4, 6, 8], 1))

    def test_target_missing_larger_than_all(self):
        """ทดสอบหาค่าที่มากกว่าทุกตัวใน List"""
        self.assertIsNone(binary_search([2, 4, 6, 8], 10))

    def test_target_missing_between_elements(self):
        """ทดสอบหาค่าที่อยู่ระหว่างกลางตัวเลขใน List แต่ไม่มีตัวมันอยู่"""
        self.assertIsNone(binary_search([2, 4, 6, 8], 5))

    # 5. ข้อมูลรูปแบบอื่นๆ (Data Variations)
    def test_negative_numbers(self):
        """ทดสอบ List ที่มีตัวเลขติดลบ"""
        self.assertEqual(binary_search([-10, -5, 0, 5, 10], -5), 1)

    def test_large_list(self):
        """ทดสอบประสิทธิภาพและความถูกต้องกับ Array ขนาดใหญ่"""
        large_list = list(range(1000))
        self.assertEqual(binary_search(large_list, 999), 999)
        self.assertIsNone(binary_search(large_list, 1000))


if __name__ == "__main__":
    unittest.main()
