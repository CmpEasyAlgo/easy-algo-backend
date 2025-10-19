"""
This module defines the algorithm registry for the algorithms available
in the system.
"""
from app.algorithms.algorithms import Algorithms
from app.algorithms.tags import Tags


ALGORITHM_REGISTRY = {
    Algorithms.BST.value: {
        "name": "Binary Search Tree",
        "description": "A binary search tree (BST) is a node-based binary tree data structure "
                       "which has the following properties: "
                       "The left subtree of a node contains only nodes with keys less than the node's key. "
                       "The right subtree of a node contains only nodes with keys greater than the node's key. "
                       "The left and right subtree each must also be a binary search tree. "
                       "There must be no duplicate nodes.",
        "tags": [Tags.TREE, Tags.BINARY_TREE, Tags.DATA_STRUCTURE],
        "operations": {
            "INSERT": {
                "fn": "placeholder_for_bst_insert_function",
                "args": {"value": int},
                "label": "Insert",
                "description": "Inserts a value into the BST."
            },
            "SEARCH": {
                "fn": "placeholder_for_bst_search_function",
                "args": {"value": int},
                "label": "Search",
                "description": "Searches for a value in the BST."
            },
            "DELETE": {
                "fn": "placeholder_for_bst_delete_function",
                "args": {"value": int},
                "label": "Delete",
                "description": "Deletes a value from the BST."
            }
        }
    }
}