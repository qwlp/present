// Authors: Panya Phal
// Group 1: Riverside Library
// Data Structure 2: Binary Search Tree (BST) built from scratch.

/**
 * An unbalanced binary search tree of books, ordered by book number.
 * Average add, find and remove cost is O(log n) for a suitably shaped tree;
 * a skewed tree has O(n) worst-case cost.
 *
 * @author Panya Phal
 */
public class BookBST {
    /**
     * A tree node containing one book and references to its children.
     */
    private static class Node {
        /** The book stored in this node. */
        Book data;

        /** The subtree containing smaller book numbers. */
        Node left;

        /** The subtree containing larger book numbers. */
        Node right;

        /**
         * Creates a leaf node containing the given book.
         *
         * @param data the book stored in this node
         */
        Node(Book data) {
            this.data = data;
        }
    }

    /** The root node, or {@code null} for an empty tree. */
    private Node root;

    /** The number of books in the tree. */
    private int size;

    /**
     * Creates an empty binary search tree.
     */
    public BookBST() {
        this.root = null;
        this.size = 0;
    }

    /**
     * Inserts a book or replaces the record with the same book number.
     *
     * @param book the non-null book to store
     * @return {@code true} after insertion or replacement
     */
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

    /**
     * Removes a matching book while preserving tree ordering.
     *
     * @param bookNumber the book number to remove
     * @return {@code true} if removed, or {@code false} if absent
     */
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

    /**
     * Follows child references to find a book by its number.
     *
     * @param bookNumber the book number to locate
     * @return the matching book, or {@code null} if absent
     */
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

    /**
     * Prints books in ascending number order, or an empty-tree message.
     * Uses an explicit O(n) reference array rather than recursive calls.
     */
    public void display() {
        if (root == null) {
            System.out.println("  [BST is empty]");
            return;
        }
        Node[] stack = new Node[size];
        int top = 0;
        Node current = root;
        while (current != null || top > 0) {
            while (current != null) {
                stack[top++] = current;
                current = current.left;
            }
            current = stack[--top];
            System.out.println("  " + current.data);
            current = current.right;
        }
    }

    /**
     * Computes tree height iteratively using O(n) temporary storage.
     *
     * @return the number of nodes on the longest root-to-leaf path, or zero if empty
     */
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

    /**
     * Returns the number of books stored in the tree.
     *
     * @return the current size
     */
    public int getSize() {
        return size;
    }
}
