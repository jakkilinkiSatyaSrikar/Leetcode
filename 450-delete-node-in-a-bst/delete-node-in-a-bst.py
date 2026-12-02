# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: TreeNode | None, key: int) -> TreeNode | None:
        if root!=None:
            if root.val == key and root.left == None and root.right == None:
                root = None
                return root
        def GetTree(left,right):
            if right == None:
                return left
            if left == None:
                return right
            r = right
            while r.left:
                r = r.left
            r.left = left
            return right
        t = root
        while t:
            if t.val>key:
                if t.left!=None:
                    if t.left.val == key:
                        if t.left.left == None and t.left.right == None:
                            t.left = None
                            return root
                        else:
                            tree = GetTree(t.left.left,t.left.right)
                            print("Tree we got:",tree)
                            t.left.val = tree.val
                            t.left.left = tree.left
                            t.left.right = tree.right
                            return root
                    else:
                        t = t.left
                else:
                    t = t.left
            elif t.val<key:
                if t.right!=None:
                    if t.right.val == key:
                        if t.right.left == None and t.right.right == None:
                            t.right = None
                            return root
                        else:
                            tree = GetTree(t.right.left,t.right.right)
                            t.right.val = tree.val
                            t.right.left = tree.left
                            t.right.right = tree.right
                            return root
                    else:
                        t = t.right
                else:
                    t = t.right
            elif t.val==key:
                print("val:",t.val,"Left:",t.left,"Right:",t.right)
                if(t.left == None and t.right==None):
                    t.val = None
                    return root
                tree = GetTree(t.left,t.right)
                print(tree)
                if tree==None:
                    t.val = None
                else:
                    t.val = tree.val
                    t.left = tree.left
                    t.right = tree.right
                return root
        return root