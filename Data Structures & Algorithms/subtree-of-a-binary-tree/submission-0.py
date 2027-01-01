# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        ids= {}

        def shape_id(node, seen=None):
            if not node :
                return 0
            key = (node.val,shape_id(node.left,seen),shape_id(node.right,seen))
            if key not in ids:
                ids[key] = len(ids)+1
            sid= ids[key]
            if seen is not None:
                seen.add(sid)
            return sid
        
        target= shape_id(subRoot)
        seen= set()
        shape_id(root,seen)
        return target in seen