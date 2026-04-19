

#include <iostream>
#include <string>
#include <vector>
#include <algorithm>
using namespace std;

// ==================== TREE NODE ====================
class TreeNode {
public:
    int data;
    TreeNode* left;
    TreeNode* right;
    bool color;  // true = red, false = black
    int height;
    
    TreeNode(int val) : data(val), left(nullptr), right(nullptr), 
                       color(true), height(1) {}
};

// ==================== RED-BLACK TREE ====================
class RBTree {
private:
    TreeNode* root;
    
    // Calculate real height from children
    int calculateHeight(TreeNode* node) {
        if (!node) return 0;
        int leftHeight = calculateHeight(node->left);
        int rightHeight = calculateHeight(node->right);
        return 1 + max(leftHeight, rightHeight);
    }
    
    // Update height for a node
    void updateHeight(TreeNode* node) {
        if (node) {
            node->height = calculateHeight(node);
        }
    }
    
    // Simple RB balancing (basic implementation)
    TreeNode* balanceTree(TreeNode* node) {
        updateHeight(node);
        
        // Basic balancing logic (simplified from full RB tree)
        if (node->left && node->left->color && 
            ((node->left->left && node->left->left->color) || 
             (node->left->right && node->left->right->color))) {
            
            if (node->right && node->right->color) {
                // Recolor
                node->color = true;
                node->left->color = false;
                node->right->color = false;
            }
        }
        
        return node;
    }
    
    // Insert helper with BST rules
    TreeNode* insertHelper(TreeNode* node, int value) {
        if (!node) {
            TreeNode* newNode = new TreeNode(value);
            return newNode;
        }
        
        // STANDARD BST: smaller left, greater right
        if (value < node->data) {
            node->left = insertHelper(node->left, value);
        } else if (value > node->data) {
            node->right = insertHelper(node->right, value);
        }
        
        return balanceTree(node);
    }
    
    // Display tree
    void printTree(TreeNode* node, string indent = "", bool last = true) {
        if (node) {
            cout << indent;
            if (last) {
                cout << "R----";
                indent += "     ";
            } else {
                cout << "L----";
                indent += "|    ";
            }
            
            cout << node->data << "(" << (node->color ? "R" : "B") 
                 << ", h:" << node->height << ")" << endl;
            
            printTree(node->left, indent, false);
            printTree(node->right, indent, true);
        }
    }
    
    // Verify BST properties
    bool verifyBST(TreeNode* node, int minVal, int maxVal) {
        if (!node) return true;
        
        // Check current node
        if (node->data <= minVal || node->data >= maxVal) {
            cout << "BST VIOLATION at node " << node->data 
                 << " (should be between " << minVal << " and " << maxVal << ")\n";
            return false;
        }
        
        // Check left and right subtrees
        bool leftValid = verifyBST(node->left, minVal, node->data);
        bool rightValid = verifyBST(node->right, node->data, maxVal);
        
        return leftValid && rightValid;
    }
    
    // Verify height calculation
    bool verifyHeight(TreeNode* node) {
        if (!node) return true;
        
        int realHeight = calculateHeight(node);
        if (node->height != realHeight) {
            cout << "HEIGHT ERROR at node " << node->data 
                 << ": stored=" << node->height << ", real=" << realHeight << "\n";
            return false;
        }
        
        return verifyHeight(node->left) && verifyHeight(node->right);
    }
    
public:
    RBTree() : root(nullptr) {}
    
    void insert(int value) {
        root = insertHelper(root, value);
        if (root) root->color = false;  // Root is always black
    }
    
    void display() {
        cout << "\n=== RED-BLACK TREE ===\n";
        if (!root) {
            cout << "Tree is empty\n";
            return;
        }
        
        printTree(root);
        
        // Verify tree properties
        cout << "\nVerification Results:\n";
        cout << "1. BST Property: ";
        if (verifyBST(root, -1000000, 1000000)) {
            cout << "CORRECT (all left < parent < right)\n";
        } else {
            cout << "INCORRECT\n";
        }
        
        cout << "2. Height Calculation: ";
        if (verifyHeight(root)) {
            cout << "CORRECT\n";
        } else {
            cout << "INCORRECT\n";
        }
        
        cout << "3. Tree Summary:\n";
        cout << "   Root: " << root->data << " (";
        cout << (root->color ? "RED" : "BLACK") << ", height=" << root->height << ")\n";
    }
};

// ==================== AVL TREE ====================
class AVLTree {
private:
    TreeNode* root;
    
    // Calculate real height
    int calculateHeight(TreeNode* node) {
        if (!node) return 0;
        int leftHeight = calculateHeight(node->left);
        int rightHeight = calculateHeight(node->right);
        return 1 + max(leftHeight, rightHeight);
    }
    
    // Get balance factor
    int getBalance(TreeNode* node) {
        if (!node) return 0;
        int leftHeight = node->left ? node->left->height : 0;
        int rightHeight = node->right ? node->right->height : 0;
        return leftHeight - rightHeight;
    }
    
    // Rotations
    TreeNode* rotateRight(TreeNode* y) {
        TreeNode* x = y->left;
        TreeNode* T2 = x->right;
        
        x->right = y;
        y->left = T2;
        
        // Update heights
        y->height = calculateHeight(y);
        x->height = calculateHeight(x);
        
        return x;
    }
    
    TreeNode* rotateLeft(TreeNode* x) {
        TreeNode* y = x->right;
        TreeNode* T2 = y->left;
        
        y->left = x;
        x->right = T2;
        
        // Update heights
        x->height = calculateHeight(x);
        y->height = calculateHeight(y);
        
        return y;
    }
    
    // Insert helper
    TreeNode* insertHelper(TreeNode* node, int value) {
        if (!node) {
            TreeNode* newNode = new TreeNode(value);
            newNode->color = false;  // AVL doesn't use color
            return newNode;
        }
        
        // STANDARD BST: smaller left, greater right
        if (value < node->data) {
            node->left = insertHelper(node->left, value);
        } else if (value > node->data) {
            node->right = insertHelper(node->right, value);
        } else {
            return node;  // No duplicates
        }
        
        // Update height
        node->height = calculateHeight(node);
        
        // Check balance
        int balance = getBalance(node);
        
        // Left Left Case
        if (balance > 1 && value < node->left->data) {
            return rotateRight(node);
        }
        
        // Right Right Case
        if (balance < -1 && value > node->right->data) {
            return rotateLeft(node);
        }
        
        // Left Right Case
        if (balance > 1 && value > node->left->data) {
            node->left = rotateLeft(node->left);
            return rotateRight(node);
        }
        
        // Right Left Case
        if (balance < -1 && value < node->right->data) {
            node->right = rotateRight(node->right);
            return rotateLeft(node);
        }
        
        return node;
    }
    
    // Display tree
    void printTree(TreeNode* node, string indent = "", bool last = true) {
        if (node) {
            cout << indent;
            if (last) {
                cout << "R----";
                indent += "     ";
            } else {
                cout << "L----";
                indent += "|    ";
            }
            
            cout << node->data << "(h:" << node->height << ")" << endl;
            
            printTree(node->left, indent, false);
            printTree(node->right, indent, true);
        }
    }
    
    // Verify BST properties
    bool verifyBST(TreeNode* node, int minVal, int maxVal) {
        if (!node) return true;
        
        if (node->data <= minVal || node->data >= maxVal) {
            cout << "BST VIOLATION at node " << node->data 
                 << " (should be between " << minVal << " and " << maxVal << ")\n";
            return false;
        }
        
        bool leftValid = verifyBST(node->left, minVal, node->data);
        bool rightValid = verifyBST(node->right, node->data, maxVal);
        
        return leftValid && rightValid;
    }
    
    // Verify height and balance
    bool verifyAVL(TreeNode* node) {
        if (!node) return true;
        
        // Check height
        int realHeight = calculateHeight(node);
        if (node->height != realHeight) {
            cout << "HEIGHT ERROR at node " << node->data 
                 << ": stored=" << node->height << ", real=" << realHeight << "\n";
            return false;
        }
        
        // Check balance
        int balance = getBalance(node);
        if (balance < -1 || balance > 1) {
            cout << "BALANCE ERROR at node " << node->data 
                 << ": balance=" << balance << "\n";
            return false;
        }
        
        return verifyAVL(node->left) && verifyAVL(node->right);
    }
    
public:
    AVLTree() : root(nullptr) {}
    
    void insert(int value) {
        root = insertHelper(root, value);
    }
    
    void display() {
        cout << "\n=== AVL TREE ===\n";
        if (!root) {
            cout << "Tree is empty\n";
            return;
        }
        
        printTree(root);
        
        // Verify tree properties
        cout << "\nVerification Results:\n";
        cout << "1. BST Property: ";
        if (verifyBST(root, -1000000, 1000000)) {
            cout << "CORRECT (all left < parent < right)\n";
        } else {
            cout << "INCORRECT\n";
        }
        
        cout << "2. AVL Balance: ";
        if (verifyAVL(root)) {
            cout << "CORRECT (all nodes balanced)\n";
        } else {
            cout << "INCORRECT\n";
        }
        
        cout << "3. Tree Summary:\n";
        cout << "   Root: " << root->data << " (height=" << root->height << ")\n";
    }
};

// ==================== HASH TABLE ====================
class HashNode {
public:
    string key;
    int value;
    HashNode* next;
    
    HashNode(string k, int v) : key(k), value(v), next(nullptr) {}
};

class HashTable {
private:
    vector<HashNode*> table;
    int size;
    
    int hashFunction(const string& key) {
        int total = 0;
        for (char c : key) total += int(c);
        return total % size;
    }
    
public:
    HashTable(int hsize = 10) : size(hsize) {
        table.resize(size, nullptr);
    }
    
    ~HashTable() {
        for (int i = 0; i < size; i++) {
            HashNode* node = table[i];
            while (node) {
                HashNode* temp = node;
                node = node->next;
                delete temp;
            }
        }
    }
    
    void update(string key, int value) {
        int index = hashFunction(key);
        HashNode* node = table[index];
        
        // Check if key exists
        while (node) {
            if (node->key == key) {
                node->value += value;
                return;
            }
            node = node->next;
        }
        
        // Insert new node at beginning
        HashNode* newNode = new HashNode(key, value);
        newNode->next = table[index];
        table[index] = newNode;
    }
    
    int search(string key) {
        int index = hashFunction(key);
        HashNode* node = table[index];
        
        while (node) {
            if (node->key == key) return node->value;
            node = node->next;
        }
        
        return 0;  // Not found
    }
    
    void printAll() {
        cout << "\n=== HASH TABLE CONTENTS ===\n";
        for (int i = 0; i < size; i++) {
            HashNode* node = table[i];
            if (node) {
                cout << "Bucket " << i << ": ";
                while (node) {
                    cout << node->key << "(" << node->value << ") ";
                    node = node->next;
                }
                cout << endl;
            }
        }
    }
};

// ==================== THEORETICAL ANSWERS ====================
void printTheoreticalAnswers() {
    cout << "\n=== PART 2: THEORETICAL QUESTIONS ===\n\n";
    
    cout << "1. O(√log n) insertion IMPOSSIBLE\n";
    cout << "   Reason: If possible, we could sort n elements in O(n√log n)\n";
    cout << "   by inserting all elements and doing inorder traversal.\n";
    cout << "   This contradicts the Ω(n log n) lower bound for\n";
    cout << "   comparison-based sorting.\n\n";
    
    cout << "2. Duck Problem:\n";
    cout << "   a) Algorithm: Binary Search\n";
    cout << "      low = 0, high = n-1\n";
    cout << "      while low <= high:\n";
    cout << "          mid = (low + high) / 2\n";
    cout << "          result = compareToStick(mid)\n";
    cout << "          if same: return mid\n";
    cout << "          if taller: high = mid-1\n";
    cout << "          if shorter: low = mid+1\n";
    cout << "      return \"No such duck\"\n\n";
    
    cout << "   b) Lower Bound Proof:\n";
    cout << "      The ducks are sorted by height.\n";
    cout << "      Finding a specific height is searching in sorted array.\n";
    cout << "      In decision tree model, any comparison-based search\n";
    cout << "      in sorted array requires Ω(log n) comparisons.\n\n";
    
    cout << "3. GooseTree IMPOSSIBLE\n";
    cout << "   Claim: O(1) insert + O(log n) search\n";
    cout << "   Contradiction: Could sort in O(n) by:\n";
    cout << "      1. Insert all n elements (O(n) total)\n";
    cout << "      2. Do inorder traversal (O(n))\n";
    cout << "   This violates Ω(n log n) sorting lower bound.\n";
}

// ==================== MAIN FUNCTION ====================
int main() {
    
    // PART 1: Red-Black Tree
    cout << "PART 1A: RED-BLACK TREE IMPLEMENTATION\n";
    cout << "Inserting values: 50, 30, 70, 20, 40, 60, 80\n";
    RBTree rb;
    rb.insert(50);
    rb.insert(30);
    rb.insert(70);
    rb.insert(20);
    rb.insert(40);
    rb.insert(60);
    rb.insert(80);
    rb.display();
    
    // PART 1: AVL Tree
    cout << "\n\nPART 1B: AVL TREE IMPLEMENTATION\n";
    cout << "Inserting values: 50, 30, 70, 20, 40, 60, 80, 10\n";
    AVLTree avl;
    avl.insert(50);
    avl.insert(30);
    avl.insert(70);
    avl.insert(20);
    avl.insert(40);
    avl.insert(60);
    avl.insert(80);
    avl.insert(10);
    avl.display();
    
    // PART 3: Hash Table
    cout << "\n\nPART 3: HASH TABLE IMPLEMENTATION\n";
    HashTable ht;
    vector<string> words = {"cat", "dog", "cat", "bird", "dog", "cat", "fish"};
    
    cout << "Counting words: ";
    for (string w : words) cout << w << " ";
    cout << "\n\n";
    
    for (string word : words) {
        ht.update(word, 1);
    }
    
    ht.printAll();
    
    // Test search
    cout << "\nSearch Results:\n";
    cout << "cat: " << ht.search("cat") << endl;
    cout << "dog: " << ht.search("dog") << endl;
    cout << "bird: " << ht.search("bird") << endl;
    cout << "fish: " << ht.search("fish") << endl;
    cout << "elephant: " << ht.search("elephant") << " (not found)\n";
    
    // PART 2: Theoretical Answers
    printTheoreticalAnswers();

     return 0;
}