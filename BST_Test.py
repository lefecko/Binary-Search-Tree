import unittest
from Binary_Search_Tree import Binary_Search_Tree

class DSQTester(unittest.TestCase):
    
    def setUp(self):
        self.__BST = Binary_Search_Tree()

    def test_empty_string(self):
        self.assertEqual('[ ]', str(self.__BST))

    def test_empty_height(self):
        self.assertEqual(0, self.__BST.get_height())
    
    def test_empty_traversal(self):
        self.assertEqual('[ ]', self.__BST.in_order())
        self.assertEqual('[ ]', self.__BST.pre_order())
        self.assertEqual('[ ]', self.__BST.post_order())
    
    # Note: From this point on, I will test string with the traversals as "self.assertEqual(str(self.__BST), self.__BST.in_order())"
    # the string method just calls the in order traversal, so if I test the in order and make sure it's the same as the string,
    # the string will be properly tested

    #tests for inserts

    def test_tree_height_1_element(self):
        self.__BST.insert_element(1)
        self.assertEqual(1, self.__BST.get_height())

    def test_tree_traversal_1_element(self):
        self.__BST.insert_element(1)
        self.assertEqual('[ 1 ]', self.__BST.in_order())
        self.assertEqual('[ 1 ]', self.__BST.pre_order())
        self.assertEqual('[ 1 ]', self.__BST.post_order())
        self.assertEqual(str(self.__BST), self.__BST.in_order())
        self.assertEqual([1], self.__BST.to_list())

    def test_tree_height_2_elements(self):
        self.__BST.insert_element(1)
        self.__BST.insert_element(2)
        self.assertEqual(2, self.__BST.get_height())

    def test_tree_traversal_2_elements(self):
        self.__BST.insert_element(1)
        self.__BST.insert_element(2)
        self.assertEqual('[ 1, 2 ]', self.__BST.in_order())
        self.assertEqual('[ 1, 2 ]', self.__BST.pre_order())
        self.assertEqual('[ 2, 1 ]', self.__BST.post_order())
        self.assertEqual(str(self.__BST), self.__BST.in_order())
        self.assertEqual([1,2], self.__BST.to_list())

    def test_tree_height_3_elements_no_rotate(self):
        self.__BST.insert_element(2)
        self.__BST.insert_element(1)
        self.__BST.insert_element(3)
        self.assertEqual(2, self.__BST.get_height())

    def test_tree_traversal_3_elements_no_rotate(self):
        self.__BST.insert_element(2)
        self.__BST.insert_element(1)
        self.__BST.insert_element(3)
        self.assertEqual('[ 1, 2, 3 ]', self.__BST.in_order())
        self.assertEqual('[ 2, 1, 3 ]', self.__BST.pre_order())
        self.assertEqual('[ 1, 3, 2 ]', self.__BST.post_order())
        self.assertEqual(str(self.__BST), self.__BST.in_order())
        self.assertEqual([1,2,3], self.__BST.to_list())

    def test_tree_height_3_elements_SRR(self):
        self.__BST.insert_element(3)
        self.__BST.insert_element(2)
        self.__BST.insert_element(1)
        self.assertEqual(2, self.__BST.get_height())

    def test_tree_traversal_3_elements_SRR(self):
        self.__BST.insert_element(3)
        self.__BST.insert_element(2)
        self.__BST.insert_element(1)
        self.assertEqual('[ 1, 2, 3 ]', self.__BST.in_order())
        self.assertEqual('[ 2, 1, 3 ]', self.__BST.pre_order())
        self.assertEqual('[ 1, 3, 2 ]', self.__BST.post_order())
        self.assertEqual(str(self.__BST), self.__BST.in_order())
        self.assertEqual([1,2,3], self.__BST.to_list())

    def test_tree_height_3_elements_SRL(self):
        self.__BST.insert_element(1)
        self.__BST.insert_element(2)
        self.__BST.insert_element(3)
        self.assertEqual(2, self.__BST.get_height())

    def test_tree_traversal_3_elements_SRL(self):
        self.__BST.insert_element(1)
        self.__BST.insert_element(2)
        self.__BST.insert_element(3)
        self.assertEqual('[ 1, 2, 3 ]', self.__BST.in_order())
        self.assertEqual('[ 2, 1, 3 ]', self.__BST.pre_order())
        self.assertEqual('[ 1, 3, 2 ]', self.__BST.post_order())
        self.assertEqual(str(self.__BST), self.__BST.in_order())
        self.assertEqual([1,2,3], self.__BST.to_list())

    def test_tree_height_3_elements_DR_LR(self):
        self.__BST.insert_element(1)
        self.__BST.insert_element(3)
        self.__BST.insert_element(2)
        self.assertEqual(2, self.__BST.get_height())

    def test_tree_traversal_3_elements_DR_LR(self):
        self.__BST.insert_element(1)
        self.__BST.insert_element(3)
        self.__BST.insert_element(2)
        self.assertEqual('[ 1, 2, 3 ]', self.__BST.in_order())
        self.assertEqual('[ 2, 1, 3 ]', self.__BST.pre_order())
        self.assertEqual('[ 1, 3, 2 ]', self.__BST.post_order())
        self.assertEqual(str(self.__BST), self.__BST.in_order())
        self.assertEqual([1,2,3], self.__BST.to_list())

    def test_tree_height_5_elements_SRR(self):
        self.__BST.insert_element(2)
        self.__BST.insert_element(1)
        self.__BST.insert_element(3)
        self.__BST.insert_element(4)
        self.__BST.insert_element(5)
        self.assertEqual(3, self.__BST.get_height())

    def test_tree_traversal_5_elements_SRR(self):
        self.__BST.insert_element(2)
        self.__BST.insert_element(1)
        self.__BST.insert_element(3)
        self.__BST.insert_element(4)
        self.__BST.insert_element(5)
        self.assertEqual('[ 1, 2, 3, 4, 5 ]', self.__BST.in_order())
        self.assertEqual('[ 2, 1, 4, 3, 5 ]', self.__BST.pre_order())
        self.assertEqual('[ 1, 3, 5, 4, 2 ]', self.__BST.post_order())
        self.assertEqual(str(self.__BST), self.__BST.in_order())
        self.assertEqual([1,2,3,4,5], self.__BST.to_list())


    def test_tree_height_5_elements_SRL(self):
        self.__BST.insert_element(4)
        self.__BST.insert_element(5)
        self.__BST.insert_element(3)
        self.__BST.insert_element(2)
        self.__BST.insert_element(1)
        self.assertEqual(3, self.__BST.get_height())

    def test_tree_traversal_5_elements_SRL(self):
        self.__BST.insert_element(4)
        self.__BST.insert_element(5)
        self.__BST.insert_element(3)
        self.__BST.insert_element(2)
        self.__BST.insert_element(1)
        self.assertEqual('[ 1, 2, 3, 4, 5 ]', self.__BST.in_order())
        self.assertEqual('[ 4, 2, 1, 3, 5 ]', self.__BST.pre_order())
        self.assertEqual('[ 1, 3, 2, 5, 4 ]', self.__BST.post_order())
        self.assertEqual(str(self.__BST), self.__BST.in_order())
        self.assertEqual([1,2,3,4,5], self.__BST.to_list())

    def test_tree_height_5_elements_DR_RL(self):
        self.__BST.insert_element(4)
        self.__BST.insert_element(5)
        self.__BST.insert_element(1)
        self.__BST.insert_element(3)
        self.__BST.insert_element(2)
        self.assertEqual(3, self.__BST.get_height())

    def test_tree_height_5_elements_DR_RL(self):
        self.__BST.insert_element(4)
        self.__BST.insert_element(5)
        self.__BST.insert_element(1)
        self.__BST.insert_element(3)
        self.__BST.insert_element(2)
        self.assertEqual('[ 1, 2, 3, 4, 5 ]', self.__BST.in_order())
        self.assertEqual('[ 4, 2, 1, 3, 5 ]', self.__BST.pre_order())
        self.assertEqual('[ 1, 3, 2, 5, 4 ]', self.__BST.post_order())
        self.assertEqual(str(self.__BST), self.__BST.in_order())
        self.assertEqual([1,2,3,4,5], self.__BST.to_list())

    def test_tree_height_5_elements_DR_LR(self):
        self.__BST.insert_element(2)
        self.__BST.insert_element(1)
        self.__BST.insert_element(5)
        self.__BST.insert_element(3)
        self.__BST.insert_element(4)
        self.assertEqual(3, self.__BST.get_height())

    def test_tree_traversal_5_elements_DR_LR(self):
        self.__BST.insert_element(2)
        self.__BST.insert_element(1)
        self.__BST.insert_element(5)
        self.__BST.insert_element(3)
        self.__BST.insert_element(4)
        self.assertEqual('[ 1, 2, 3, 4, 5 ]', self.__BST.in_order())
        self.assertEqual('[ 2, 1, 4, 3, 5 ]', self.__BST.pre_order())
        self.assertEqual('[ 1, 3, 5, 4, 2 ]', self.__BST.post_order())
        self.assertEqual(str(self.__BST), self.__BST.in_order())
        self.assertEqual([1,2,3,4,5], self.__BST.to_list())

    def test_tree_height_15_elements(self):
        self.__BST.insert_element(56)
        self.__BST.insert_element(73)
        self.__BST.insert_element(62)
        self.__BST.insert_element(44)
        self.__BST.insert_element(31)
        self.__BST.insert_element(22)
        self.__BST.insert_element(59)
        self.__BST.insert_element(60)
        self.__BST.insert_element(47)
        self.__BST.insert_element(61)
        self.__BST.insert_element(15)
        self.__BST.insert_element(35)
        self.__BST.insert_element(38)
        self.__BST.insert_element(40)
        self.__BST.insert_element(32)
        self.assertEqual(5, self.__BST.get_height())

    def test_tree_traversal_5_elements(self):
        self.__BST.insert_element(56)
        self.__BST.insert_element(73)
        self.__BST.insert_element(62)
        self.__BST.insert_element(44)
        self.__BST.insert_element(31)
        self.__BST.insert_element(22)
        self.__BST.insert_element(59)
        self.__BST.insert_element(60)
        self.__BST.insert_element(47)
        self.__BST.insert_element(61)
        self.__BST.insert_element(15)
        self.__BST.insert_element(35)
        self.__BST.insert_element(38)
        self.__BST.insert_element(40)
        self.__BST.insert_element(32)
        self.assertEqual('[ 15, 22, 31, 32, 35, 38, 40, 44, 47, 56, 59, 60, 61, 62, 73 ]', self.__BST.in_order())
        self.assertEqual('[ 59, 35, 22, 15, 31, 32, 44, 38, 40, 56, 47, 62, 60, 61, 73 ]', self.__BST.pre_order())
        self.assertEqual('[ 15, 32, 31, 22, 40, 38, 47, 56, 44, 35, 61, 60, 73, 62, 59 ]', self.__BST.post_order())
        self.assertEqual(str(self.__BST), self.__BST.in_order())
        self.assertEqual([15,22,31,32,35,38,40,44,47,56,59,60,61,62,73], self.__BST.to_list())

    #tests for deletions

    def test_tree_insert_delete_1_height(self):
        self.__BST.insert_element(1)
        self.__BST.remove_element(1)
        self.assertEqual(0, self.__BST.get_height())

    def test_tree_insert_delete_1_traversal(self):
        self.__BST.insert_element(1)
        self.__BST.remove_element(1)
        self.assertEqual('[ ]', self.__BST.in_order())
        self.assertEqual('[ ]', self.__BST.pre_order())
        self.assertEqual('[ ]', self.__BST.post_order())
        self.assertEqual(str(self.__BST), self.__BST.in_order())
        self.assertEqual([], self.__BST.to_list())

    def test_tree_insert_delete_3_height(self):
            self.__BST.insert_element(2)
            self.__BST.insert_element(1)
            self.__BST.insert_element(3)
            self.__BST.remove_element(1)
            self.assertEqual(2, self.__BST.get_height())

    def test_tree_insert_delete_3_traversal(self):
        self.__BST.insert_element(2)
        self.__BST.insert_element(1)
        self.__BST.insert_element(3)
        self.__BST.remove_element(1)
        self.assertEqual('[ 2, 3 ]', self.__BST.in_order())
        self.assertEqual('[ 2, 3 ]', self.__BST.pre_order())
        self.assertEqual('[ 3, 2 ]', self.__BST.post_order())
        self.assertEqual(str(self.__BST), self.__BST.in_order())
        self.assertEqual([2,3], self.__BST.to_list())

    def test_tree_insert_delete_SRR_height(self):
            self.__BST.insert_element(3)
            self.__BST.insert_element(4)
            self.__BST.insert_element(2)
            self.__BST.insert_element(1)
            self.__BST.remove_element(4)
            self.assertEqual(2, self.__BST.get_height())

    def test_tree_insert_delete_SRR_traversal(self):
            self.__BST.insert_element(3)
            self.__BST.insert_element(4)
            self.__BST.insert_element(2)
            self.__BST.insert_element(1)
            self.__BST.remove_element(4)
            self.assertEqual('[ 1, 2, 3 ]', self.__BST.in_order())
            self.assertEqual('[ 2, 1, 3 ]', self.__BST.pre_order())
            self.assertEqual('[ 1, 3, 2 ]', self.__BST.post_order())
            self.assertEqual(str(self.__BST), self.__BST.in_order())
            self.assertEqual([1,2,3], self.__BST.to_list())

    def test_tree_insert_delete_SRL_height(self):
            self.__BST.insert_element(2)
            self.__BST.insert_element(1)
            self.__BST.insert_element(3)
            self.__BST.insert_element(4)
            self.__BST.remove_element(1)
            self.assertEqual(2, self.__BST.get_height())

    def test_tree_insert_delete_SRL_traversal(self):
            self.__BST.insert_element(2)
            self.__BST.insert_element(1)
            self.__BST.insert_element(3)
            self.__BST.insert_element(4)
            self.__BST.remove_element(1)
            self.assertEqual('[ 2, 3, 4 ]', self.__BST.in_order())
            self.assertEqual('[ 3, 2, 4 ]', self.__BST.pre_order())
            self.assertEqual('[ 2, 4, 3 ]', self.__BST.post_order())
            self.assertEqual(str(self.__BST), self.__BST.in_order())
            self.assertEqual([2,3,4], self.__BST.to_list())

    def test_tree_insert_delete_DR_RL_height(self):
            self.__BST.insert_element(3)
            self.__BST.insert_element(4)
            self.__BST.insert_element(1)
            self.__BST.insert_element(2)
            self.__BST.remove_element(4)
            self.assertEqual(2, self.__BST.get_height())

    def test_tree_insert_delete_DR_RL_traversal(self):
            self.__BST.insert_element(3)
            self.__BST.insert_element(4)
            self.__BST.insert_element(1)
            self.__BST.insert_element(2)
            self.__BST.remove_element(4)
            self.assertEqual('[ 1, 2, 3 ]', self.__BST.in_order())
            self.assertEqual('[ 2, 1, 3 ]', self.__BST.pre_order())
            self.assertEqual('[ 1, 3, 2 ]', self.__BST.post_order())
            self.assertEqual(str(self.__BST), self.__BST.in_order())
            self.assertEqual([1,2,3], self.__BST.to_list())

    def test_tree_insert_delete_DR_LR_height(self):
            self.__BST.insert_element(2)
            self.__BST.insert_element(1)
            self.__BST.insert_element(4)
            self.__BST.insert_element(3)
            self.__BST.remove_element(1)
            self.assertEqual(2, self.__BST.get_height())

    def test_tree_insert_delete_DR_LR_traversal(self):
            self.__BST.insert_element(2)
            self.__BST.insert_element(1)
            self.__BST.insert_element(4)
            self.__BST.insert_element(3)
            self.__BST.remove_element(1)
            self.assertEqual('[ 2, 3, 4 ]', self.__BST.in_order())
            self.assertEqual('[ 3, 2, 4 ]', self.__BST.pre_order())
            self.assertEqual('[ 2, 4, 3 ]', self.__BST.post_order())
            self.assertEqual(str(self.__BST), self.__BST.in_order())
            self.assertEqual([2,3,4], self.__BST.to_list())
    
    def test_tree_insert_delete_two_children_height(self):
        self.__BST.insert_element(50)
        self.__BST.insert_element(80)
        self.__BST.insert_element(100)
        self.__BST.insert_element(90)
        self.__BST.insert_element(120)
        self.__BST.insert_element(85)
        self.__BST.insert_element(150)
        self.__BST.remove_element(90)
        self.__BST.remove_element(100)
        self.__BST.remove_element(120)
        self.assertEqual(3, self.__BST.get_height())

    def test_tree_insert_delete_two_children_traversal(self):
        self.__BST.insert_element(50)
        self.__BST.insert_element(80)
        self.__BST.insert_element(100)
        self.__BST.insert_element(90)
        self.__BST.insert_element(120)
        self.__BST.insert_element(85)
        self.__BST.insert_element(150)
        self.__BST.remove_element(90)
        self.__BST.remove_element(100)
        self.__BST.remove_element(120)
        self.assertEqual('[ 50, 80, 85, 150 ]', self.__BST.in_order())
        self.assertEqual('[ 80, 50, 150, 85 ]', self.__BST.pre_order())
        self.assertEqual('[ 50, 85, 150, 80 ]', self.__BST.post_order())
        self.assertEqual(str(self.__BST), self.__BST.in_order())
        self.assertEqual([50,80,85,150], self.__BST.to_list())

    def test_tree_insert_delete_multiple_rotations_height(self):
        self.__BST.insert_element(21)
        self.__BST.insert_element(13)
        self.__BST.insert_element(29)
        self.__BST.insert_element(8)
        self.__BST.insert_element(18)
        self.__BST.insert_element(26)
        self.__BST.insert_element(32)
        self.__BST.insert_element(5)
        self.__BST.insert_element(11)
        self.__BST.insert_element(16)
        self.__BST.insert_element(20)
        self.__BST.insert_element(24)
        self.__BST.insert_element(28)
        self.__BST.insert_element(31)
        self.__BST.insert_element(33)
        self.__BST.insert_element(3)
        self.__BST.insert_element(7)
        self.__BST.insert_element(10)
        self.__BST.insert_element(12)
        self.__BST.insert_element(15)
        self.__BST.insert_element(17)
        self.__BST.insert_element(19)
        self.__BST.insert_element(23)
        self.__BST.insert_element(25)
        self.__BST.insert_element(27)
        self.__BST.insert_element(30)
        self.__BST.insert_element(2)
        self.__BST.insert_element(4)
        self.__BST.insert_element(6)
        self.__BST.insert_element(9)
        self.__BST.insert_element(14)
        self.__BST.insert_element(22)
        self.__BST.insert_element(1)
        self.__BST.remove_element(33)
        self.assertEqual(6, self.__BST.get_height())

    def test_tree_insert_delete_multiple_rotations_traversal(self):
        self.__BST.insert_element(21)
        self.__BST.insert_element(13)
        self.__BST.insert_element(29)
        self.__BST.insert_element(8)
        self.__BST.insert_element(18)
        self.__BST.insert_element(26)
        self.__BST.insert_element(32)
        self.__BST.insert_element(5)
        self.__BST.insert_element(11)
        self.__BST.insert_element(16)
        self.__BST.insert_element(20)
        self.__BST.insert_element(24)
        self.__BST.insert_element(28)
        self.__BST.insert_element(31)
        self.__BST.insert_element(33)
        self.__BST.insert_element(3)
        self.__BST.insert_element(7)
        self.__BST.insert_element(10)
        self.__BST.insert_element(12)
        self.__BST.insert_element(15)
        self.__BST.insert_element(17)
        self.__BST.insert_element(19)
        self.__BST.insert_element(23)
        self.__BST.insert_element(25)
        self.__BST.insert_element(27)
        self.__BST.insert_element(30)
        self.__BST.insert_element(2)
        self.__BST.insert_element(4)
        self.__BST.insert_element(6)
        self.__BST.insert_element(9)
        self.__BST.insert_element(14)
        self.__BST.insert_element(22)
        self.__BST.insert_element(1)
        self.__BST.remove_element(33)
        self.assertEqual('[ 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32 ]', self.__BST.in_order())
        self.assertEqual('[ 13, 8, 5, 3, 2, 1, 4, 7, 6, 11, 10, 9, 12, 21, 18, 16, 15, 14, 17, 20, 19, 26, 24, 23, 22, 25, 29, 28, 27, 31, 30, 32 ]', self.__BST.pre_order())
        self.assertEqual('[ 1, 2, 4, 3, 6, 7, 5, 9, 10, 12, 11, 8, 14, 15, 17, 16, 19, 20, 18, 22, 23, 25, 24, 27, 28, 30, 32, 31, 29, 26, 21, 13 ]', self.__BST.post_order())
        self.assertEqual(str(self.__BST), self.__BST.in_order())
        self.assertEqual([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32], self.__BST.to_list())

if __name__ == '__main__':
  unittest.main()