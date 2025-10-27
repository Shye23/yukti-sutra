class TreeNode:
    def __init__(self, data):
        self.data = data
        self.children = []

    def add_child(self, child_node):
        self.children.append(child_node)

    def remove_child(self, child_node):
        self.children.remove(child_node)

    def get_children(self):
        return self.children

    def __repr__(self):
        return f"TreeNode({self.data})"


class Tree:
    def __init__(self, root_data):
        self.root = TreeNode(root_data)

    def add_node(self, parent_node_data, child_node_data):
        parent_node = self.find_node(self.root, parent_node_data)
        if parent_node:
            parent_node.add_child(TreeNode(child_node_data))

    def find_node(self, current_node, target_data):
        if current_node.data == target_data:
            return current_node
        for child in current_node.get_children():
            result = self.find_node(child, target_data)
            if result:
                return result
        return None

    def __repr__(self):
        return f"Tree(root={self.root})"