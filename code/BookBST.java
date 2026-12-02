// Authors: Member 3 (Structure Builder 2), Member 1 (Team Lead)
// Group 1: Riverside Library
// Data Structure 2: Binary Search Tree (BST) built from scratch.

public class BookBST {
    private static class Node {
        Book data;
        Node left;
        Node right;

        Node(Book data) {
            this.data = data;
        }
    }

    private Node root;
    private int size;

    // Initializes an empty binary search tree.
    public BookBST() {
        this.root = null;
        this.size = 0;
    }

    // Inserts a book record into the binary search tree ordered by book number.
    public boolean add(Book book) {
        Node newNode = new Node(book);
        if (root == null) {
            root = newNode;
            size++;
            return true;
        }
        Node current = root;
        while (true) {
            int key = book.getBookNumber();
            int curKey = current.data.getBookNumber();
            if (key < curKey) {
                if (current.left == null) {
                    current.left = newNode;
                    size++;
                    return true;
                }
                current = current.left;
            } else if (key > curKey) {
                if (current.right == null) {
                    current.right = newNode;
                    size++;
                    return true;
                }
                current = current.right;
            } else {
                current.data = book;
                return true;
            }
        }
    }

    // Removes the book matching the given book number while preserving BST ordering.
    public boolean remove(int bookNumber) {
        Node parent = null;
        Node current = root;
        while (current != null && current.data.getBookNumber() != bookNumber) {
            parent = current;
            if (bookNumber < current.data.getBookNumber()) {
                current = current.left;
            } else {
                current = current.right;
            }
        }
        if (current == null) {
            return false;
        }

        if (current.left != null && current.right != null) {
            Node succParent = current;
            Node succ = current.right;
            while (succ.left != null) {
                succParent = succ;
                succ = succ.left;
            }
            current.data = succ.data;
            parent = succParent;
            current = succ;
        }

        Node child = (current.left != null) ? current.left : current.right;
        if (parent == null) {
            root = child;
        } else if (parent.left == current) {
            parent.left = child;
        } else {
            parent.right = child;
        }
        size--;
        return true;
    }

    // Traverses left or right branches to locate a book by its book number.
    public Book find(int bookNumber) {
        Node current = root;
        while (current != null) {
            int curKey = current.data.getBookNumber();
            if (bookNumber == curKey) {
                return current.data;
            } else if (bookNumber < curKey) {
                current = current.left;
            } else {
                current = current.right;
            }
        }
        return null;
    }

    // Displays all book records in ascending book number order using in-order traversal.
    public void display() {
        if (root == null) {
            System.out.println("  [BST is empty]");
            return;
        }
        displayInOrder(root);
    }

    private void displayInOrder(Node node) {
        if (node == null) {
            return;
        }
        displayInOrder(node.left);
        System.out.println("  " + node.data);
        displayInOrder(node.right);
    }

    // Computes the maximum depth of the tree iteratively to inspect skew and imbalance.
    public int getHeight() {
        if (root == null) {
            return 0;
        }
        Node[] stackNodes = new Node[size + 1];
        int[] stackDepths = new int[size + 1];
        int top = 0;
        stackNodes[top] = root;
        stackDepths[top] = 1;
        top++;
        int maxDepth = 0;
        while (top > 0) {
            top--;
            Node n = stackNodes[top];
            int d = stackDepths[top];
            if (d > maxDepth) {
                maxDepth = d;
            }
            if (n.left != null) {
                stackNodes[top] = n.left;
                stackDepths[top] = d + 1;
                top++;
            }
            if (n.right != null) {
                stackNodes[top] = n.right;
                stackDepths[top] = d + 1;
                top++;
            }
        }
        return maxDepth;
    }

    // Returns the number of book records stored in the tree.
    public int getSize() {
        return size;
    }
}
