#Huffman Coding Tree Construction.
import heapq

# Node class for Huffman Tree
class Node:
    def __init__(self, freq, char=None, left=None, right=None):
        self.freq = freq
        self.char = char
        self.left = left
        self.right = right

    # For priority queue comparison
    def __lt__(self, other):
        return self.freq < other.freq

# Function to print codes
def print_codes(node, code=""):
    if node is None:
        return

    # Leaf node
    if node.char is not None:
        print(f"{node.char}: {code}")
        return

    print_codes(node.left, code + "0")
    print_codes(node.right, code + "1")

# Huffman Tree Construction
def huffman_coding(char_freq):
    heap = []

    # Create leaf nodes
    for char, freq in char_freq.items():
        heapq.heappush(heap, Node(freq, char))

    # Build tree
    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)

        merged = Node(left.freq + right.freq, left=left, right=right)
        heapq.heappush(heap, merged)

    root = heap[0]
    print("Huffman Codes:")
    print_codes(root)

# Example
char_freq = {'A': 5, 'B': 9, 'C': 12, 'D': 13, 'E': 16, 'F': 45}
huffman_coding(char_freq)