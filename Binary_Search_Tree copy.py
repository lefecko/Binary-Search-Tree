class Binary_Search_Tree:
  # TODO.I have provided the public method skeletons. You will need
  # to add private methods to support the recursive algorithms
  # discussed in class

  class __BST_Node:
    # TODO The Node class is private. You may add any attributes and
    # methods you need. Recall that attributes in an inner class 
    # must be public to be reachable from the the methods.

    def __init__(self, value):
      self.value = value
      self.height = 1
      self.right = None
      self.left = None
      # TODO complete Node initialization

  def __init__(self):
    self.__root = None
    # TODO complete initialization

  def insert_element(self, value):
    # Insert the value specified into the tree at the correct
    # location based on "less is left; greater is right" binary
    # search tree ordering. If the value is already contained in
    # the tree, raise a ValueError. Your solution must be recursive.
    # This will involve the introduction of additional private
    # methods to support the recursion control variable.
    self.__root = self.__recursive_insert(value, self.__root)

  def __recursive_insert(self, val, root):
    if root is None:
      return self.__BST_Node(val)
    elif root.value==val:
      raise ValueError
    else:
      if root.value < val:
        root.right = self.__recursive_insert(val, root.right)
      if root.value > val:
        root.left = self.__recursive_insert(val, root.left)
      root.height = 1 + max(root.left.height if root.left else 0, root.right.height if root.right else 0)
      return root

  def remove_element(self, value):
    # Remove the value specified from the tree, raising a ValueError
    # if the value isn't found. When a replacement value is necessary,
    # select the minimum value to the from the right as this element's
    # replacement. Take note of when to move a node reference and when
    # to replace the value in a node instead. It is not necessary to
    # return the value (though it would reasonable to do so in some 
    # implementations). Your solution must be recursive. 
    # This will involve the introduction of additional private
    # methods to support the recursion control variable.
    self.__root = self.__recursive_delete (value, self.__root)
  
  def __recursive_delete(self,val,root):
    if root is None:
      raise ValueError
    elif val < root.value:
      root.left = self.__recursive_delete(val, root.left)
    elif val > root.value:
      root.right = self.__recursive_delete(val, root.right)
    else:
      if root.right is None:
        return root.left
      elif root.left is None:
        return root.right
      else:
        min_right = self.__find_right_min(root.right)
        root.value = min_right.value
        root.right = self.__recursive_delete(root.value, root.right)
    root.height = 1 + max(root.left.height if root.left else 0, root.right.height if root.right else 0)
    return root
  
  def __find_right_min(self, root):
    if root.left is None:
     return root
    return self.__find_right_min(root.left)

  def in_order(self):
    # Construct and return a string representing the in-order
    # traversal of the tree. Empty trees should be printed as [ ].
    # Trees with one value should be printed as [ 4 ]. Trees with more
    # than one value should be printed as [ 4, 7 ]. Note the spacing.
    # Your solution must be recursive. This will involve the introduction
    # of additional private methods to support the recursion control 
    # variable.
    if self.__root is None:
      return '[ ]'
    traversal = []
    self.__recursive_in_order(self.__root, traversal)
    return '[ ' + ', ' .join(map(str, traversal)) + ' ]'
  
  def __recursive_in_order(self, root, traversal):
    if root is None:
      return
    else:
      self.__recursive_in_order(root.left, traversal)
      traversal.append(root.value)
      self.__recursive_in_order(root.right, traversal)
        
  def pre_order(self):
    # Construct and return a string representing the pre-order
    # traversal of the tree. Empty trees should be printed as [ ].
    # Trees with one value should be printed in as [ 4 ]. Trees with
    # more than one value should be printed as [ 4, 7 ]. Note the spacing.
    # Your solution must be recursive. This will involve the introduction
    # of additional private methods to support the recursion control 
    # variable.
    if self.__root is None:
      return '[ ]'
    traversal = []
    self.__recursive_pre_order(self.__root, traversal)
    return '[ ' + ', '.join(map(str, traversal)) + ' ]'
  
  def __recursive_pre_order(self, root, traversal):
      if root is None:
        return
      else:
        traversal.append(root.value)
        self.__recursive_pre_order(root.left, traversal)
        self.__recursive_pre_order(root.right, traversal)

  def post_order(self):
    # Construct an return a string representing the post-order
    # traversal of the tree. Empty trees should be printed as [ ].
    # Trees with one value should be printed in as [ 4 ]. Trees with
    # more than one value should be printed as [ 4, 7 ]. Note the spacing.
    # Your solution must be recursive. This will involve the introduction
    # of additional private methods to support the recursion control 
    # variable.
    if self.__root is None:
      return '[ ]'
    traversal = []
    self.__recursive_post_order(self.__root, traversal)
    return '[ ' + ', '.join(map(str, traversal)) + ' ]'
  
  def __recursive_post_order(self, root, traversal):
      if root is None:
        return
      else:
        self.__recursive_post_order(root.left, traversal)
        self.__recursive_post_order(root.right, traversal)
        traversal.append(root.value)

  def to_list(self):
    # Construct and return a Python list/array containing the in-order
    # traversal of the tree. Your solution must be recursive. This will
    # involve the introduction of additional private methods to support
    # the recursion control variable.
    traversal = []
    self.__recursive_in_order(self.__root, traversal)
    return traversal
  
  def __recursive_in_order(self, root, traversal):
      if root is None:
        return
      else:
        self.__recursive_in_order(root.left, traversal)
        traversal.append(root.value)
        self.__recursive_in_order(root.right, traversal)
  
  def get_height(self):
    # return an integer that represents the height of the tree.
    # assume that an empty tree has height 0 and a tree with one
    # node has height 1. This method must operate in constant time.
    if self.__root is None:
      return 0
    else:
      return self.__root.height

  def __str__(self):
    return self.in_order()

if __name__ == '__main__':
  pass
