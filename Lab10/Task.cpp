#include <iostream>
#include <vector>
#include <queue>
#include <stack>
#include <algorithm>
#include <cstdlib>
#include <ctime>
#include <fstream>
#include <sstream>
#include <string>

using namespace std;

class Node {
public:
    int data;
    Node *parent;
    Node *left;
    Node *right;
    
    Node(int val) {
        data = val;
        parent = nullptr;
        left = nullptr;
        right = nullptr;
    }
};

class BST {
private:
    Node* root;
    
    // Helper functions
    void clearTree(Node* T) {
        if (T == nullptr) return;
        clearTree(T->left);
        clearTree(T->right);
        delete T;
    }
    
    Node* findMin(Node* T) {
        while (T != nullptr && T->left != nullptr) {
            T = T->left;
        }
        return T;
    }
    
    void transplant(Node* u, Node* v) {
        if (u->parent == nullptr) {
            root = v;
        } else if (u == u->parent->left) {
            u->parent->left = v;
        } else {
            u->parent->right = v;
        }
        if (v != nullptr) {
            v->parent = u->parent;
        }
    }
    
    Node* buildBalancedBST(int arr[], int start, int end, Node* parent) {
        if (start > end) return nullptr;
        
        int mid = (start + end) / 2;
        Node* newNode = new Node(arr[mid]);
        newNode->parent = parent;
        
        newNode->left = buildBalancedBST(arr, start, mid - 1, newNode);
        newNode->right = buildBalancedBST(arr, mid + 1, end, newNode);
        
        return newNode;
    }
    
    void printSpaces(int count) {
        for (int i = 0; i < count; i++) {
            cout << " ";
        }
    }
    
    int countNodes(Node* T) {
        if (T == nullptr) return 0;
        return 1 + countNodes(T->left) + countNodes(T->right);
    }
    
    void saveTreeHelper(Node* T, ofstream& file) {
        if (T == nullptr) {
            file << "null ";
            return;
        }
        file << T->data << " ";
        saveTreeHelper(T->left, file);
        saveTreeHelper(T->right, file);
    }
    
    Node* loadTreeHelper(ifstream& file) {
        string val;
        file >> val;
        if (val == "null") {
            return nullptr;
        }
        Node* newNode = new Node(stoi(val));
        newNode->left = loadTreeHelper(file);
        newNode->right = loadTreeHelper(file);
        if (newNode->left != nullptr) newNode->left->parent = newNode;
        if (newNode->right != nullptr) newNode->right->parent = newNode;
        return newNode;
    }

public:
    BST(void) {
        root = nullptr;
        srand(time(0));
    }
    
    BST(int arr[], int size) {
        srand(time(0));
        // Sort the array first
        vector<int> sortedArr(arr, arr + size);
        sort(sortedArr.begin(), sortedArr.end());
        
        // Remove duplicates if any and copy back to array
        vector<int> uniqueArr;
        for (int i = 0; i < sortedArr.size(); i++) {
            if (i == 0 || sortedArr[i] != sortedArr[i-1]) {
                uniqueArr.push_back(sortedArr[i]);
            }
        }
        
        int* uniqueArray = new int[uniqueArr.size()];
        for (int i = 0; i < uniqueArr.size(); i++) {
            uniqueArray[i] = uniqueArr[i];
        }
        
        root = buildBalancedBST(uniqueArray, 0, uniqueArr.size() - 1, nullptr);
        delete[] uniqueArray;
    }
    
    ~BST(void) {
        clearTree(root);
    }
    
    bool isEmpty() { return root == nullptr; }
    
    Node* getTree() { return root; }
    
    Node* insertNode(int x) {
        Node* newNode = new Node(x);
        Node* current = root;
        Node* parent = nullptr;
        
        while (current != nullptr) {
            parent = current;
            if (x < current->data) {
                current = current->left;
            } else if (x > current->data) {
                current = current->right;
            } else {
                // Duplicate value, insert in right subtree
                current = current->right;
            }
        }
        
        newNode->parent = parent;
        
        if (parent == nullptr) {
            root = newNode;
        } else if (x < parent->data) {
            parent->left = newNode;
        } else {
            parent->right = newNode;
        }
        
        return newNode;
    }
    
    Node* findNode(int x) {
        Node* current = root;
        Node* lastVisited = nullptr;
        
        while (current != nullptr) {
            lastVisited = current;
            if (x == current->data) {
                return current;
            } else if (x < current->data) {
                current = current->left;
            } else {
                current = current->right;
            }
        }
        
        return lastVisited;
    }
    
    bool deleteNode(int x) {
        bool deleted = false;
        
        while (true) {
            Node* toDelete = findNode(x);
            if (toDelete == nullptr || toDelete->data != x) {
                break;
            }
            
            if (toDelete->left == nullptr) {
                transplant(toDelete, toDelete->right);
            } else if (toDelete->right == nullptr) {
                transplant(toDelete, toDelete->left);
            } else {
                Node* successor = findMin(toDelete->right);
                if (successor->parent != toDelete) {
                    transplant(successor, successor->right);
                    successor->right = toDelete->right;
                    successor->right->parent = successor;
                }
                transplant(toDelete, successor);
                successor->left = toDelete->left;
                successor->left->parent = successor;
            }
            
            delete toDelete;
            deleted = true;
        }
        
        return deleted;
    }
    
    void inOrderTraversal(Node* T) {
        if (T == nullptr) return;
        inOrderTraversal(T->left);
        cout << T->data << " ";
        inOrderTraversal(T->right);
    }
    
    void preOrderTraversal(Node* T) {
        if (T == nullptr) return;
        cout << T->data << " ";
        preOrderTraversal(T->left);
        preOrderTraversal(T->right);
    }
    
    void postOrderTraversal(Node* T) {
        if (T == nullptr) return;
        postOrderTraversal(T->left);
        postOrderTraversal(T->right);
        cout << T->data << " ";
    }
    
    int NumberOfNodes(Node* T) {
        if (T == nullptr) return 0;
        return 1 + NumberOfNodes(T->left) + NumberOfNodes(T->right);
    }
    
    int Height(Node* T) {
        if (T == nullptr) return -1;
        return 1 + max(Height(T->left), Height(T->right));
    }
    
    bool isBST(Node* T) {
        if (T == nullptr) return true;
        
        stack<Node*> stack;
        Node* current = T;
        Node* prev = nullptr;
        
        while (current != nullptr || !stack.empty()) {
            while (current != nullptr) {
                stack.push(current);
                current = current->left;
            }
            
            current = stack.top();
            stack.pop();
            
            if (prev != nullptr && current->data <= prev->data) {
                return false;
            }
            prev = current;
            current = current->right;
        }
        
        return true;
    }
    
    void LeafNodes(Node* T) {
        if (T == nullptr) return;
        
        if (T->left == nullptr && T->right == nullptr) {
            cout << T->data << " ";
        }
        LeafNodes(T->left);
        LeafNodes(T->right);
    }
    
    bool isSparseTree(Node* T) {
        if (T == nullptr) return true;
        
        int totalNodes = NumberOfNodes(T);
        int maxNodes = (1 << (Height(T) + 1)) - 1; // 2^(h+1) - 1
        
        return (double)totalNodes / maxNodes < 0.5;
    }
    
    void visualizeTree(Node* T) {
        if (T == nullptr) {
            cout << "Tree is empty!" << endl;
            return;
        }
        
        queue<Node*> q;
        q.push(T);
        int level = 0;
        int nodesInLevel = 1;
        
        while (!q.empty()) {
            int nextLevelNodes = 0;
            int spaces = (1 << (Height(root) - level)) - 1;
            
            printSpaces(spaces * 2);
            
            for (int i = 0; i < nodesInLevel; i++) {
                Node* current = q.front();
                q.pop();
                
                if (current != nullptr) {
                    cout << current->data;
                    q.push(current->left);
                    q.push(current->right);
                    nextLevelNodes += 2;
                } else {
                    cout << " ";
                    q.push(nullptr);
                    q.push(nullptr);
                    nextLevelNodes += 2;
                }
                
                printSpaces(spaces * 4);
            }
            
            cout << endl << endl;
            level++;
            nodesInLevel = nextLevelNodes;
            
            if (level > Height(root)) break;
        }
    }
    
    void saveTree(const string& filename) {
        ofstream file(filename);
        if (!file) {
            cout << "Error opening file for writing!" << endl;
            return;
        }
        saveTreeHelper(root, file);
        file.close();
        cout << "Tree saved to " << filename << " successfully!" << endl;
    }
    
    void loadTree(const string& filename) {
        ifstream file(filename);
        if (!file) {
            cout << "Error opening file for reading!" << endl;
            return;
        }
        
        clearTree(root);
        root = loadTreeHelper(file);
        file.close();
        cout << "Tree loaded from " << filename << " successfully!" << endl;
    }
};

// Console application menu
void displayMenu() {
    cout << "\n=== Binary Search Tree Operations ===" << endl;
    cout << "1. Insert Node" << endl;
    cout << "2. Search Node" << endl;
    cout << "3. Delete Node" << endl;
    cout << "4. In-order Traversal" << endl;
    cout << "5. Pre-order Traversal" << endl;
    cout << "6. Post-order Traversal" << endl;
    cout << "7. Number of Nodes" << endl;
    cout << "8. Height of Tree" << endl;
    cout << "9. Check if BST" << endl;
    cout << "10. Print Leaf Nodes" << endl;
    cout << "11. Check if Sparse Tree" << endl;
    cout << "12. Visualize Tree" << endl;
    cout << "13. Save Tree to File" << endl;
    cout << "14. Load Tree from File" << endl;
    cout << "15. Create Tree from Array" << endl;
    cout << "0. Exit" << endl;
    cout << "Enter your choice: ";
}

int main() {
    BST tree;
    int choice, value, size;
    string filename;
    
    do {
        displayMenu();
        cin >> choice;
        
        switch (choice) {
            case 1:
                cout << "Enter value to insert: ";
                cin >> value;
                tree.insertNode(value);
                cout << "Node inserted successfully!" << endl;
                break;
                
            case 2:
                cout << "Enter value to search: ";
                cin >> value;
                {
                    Node* found = tree.findNode(value);
                    if (found != nullptr && found->data == value) {
                        cout << "Value " << value << " found in the tree!" << endl;
                    } else {
                        cout << "Value " << value << " not found!" << endl;
                        if (found != nullptr) {
                            cout << "Last visited node: " << found->data << endl;
                        }
                    }
                }
                break;
                
            case 3:
                cout << "Enter value to delete: ";
                cin >> value;
                if (tree.deleteNode(value)) {
                    cout << "Value " << value << " deleted successfully!" << endl;
                } else {
                    cout << "Value " << value << " not found in tree!" << endl;
                }
                break;
                
            case 4:
                cout << "In-order Traversal: ";
                tree.inOrderTraversal(tree.getTree());
                cout << endl;
                break;
                
            case 5:
                cout << "Pre-order Traversal: ";
                tree.preOrderTraversal(tree.getTree());
                cout << endl;
                break;
                
            case 6:
                cout << "Post-order Traversal: ";
                tree.postOrderTraversal(tree.getTree());
                cout << endl;
                break;
                
            case 7:
                cout << "Number of Nodes: " << tree.NumberOfNodes(tree.getTree()) << endl;
                break;
                
            case 8:
                cout << "Height of Tree: " << tree.Height(tree.getTree()) << endl;
                break;
                
            case 9:
                if (tree.isBST(tree.getTree())) {
                    cout << "The tree is a valid BST!" << endl;
                } else {
                    cout << "The tree is NOT a valid BST!" << endl;
                }
                break;
                
            case 10:
                cout << "Leaf Nodes: ";
                tree.LeafNodes(tree.getTree());
                cout << endl;
                break;
                
            case 11:
                if (tree.isSparseTree(tree.getTree())) {
                    cout << "The tree is sparse (filled less than 50%)" << endl;
                } else {
                    cout << "The tree is not sparse" << endl;
                }
                break;
                
            case 12:
                cout << "Tree Visualization:" << endl;
                tree.visualizeTree(tree.getTree());
                break;
                
            case 13:
                cout << "Enter filename to save: ";
                cin >> filename;
                tree.saveTree(filename);
                break;
                
            case 14:
                cout << "Enter filename to load: ";
                cin >> filename;
                tree.loadTree(filename);
                break;
                
            case 15:
                cout << "Enter number of elements: ";
                cin >> size;
                if (size > 0) {
                    int* arr = new int[size];
                    cout << "Enter " << size << " elements: ";
                    for (int i = 0; i < size; i++) {
                        cin >> arr[i];
                    }
                    BST newTree(arr, size);
                    tree = newTree;
                    delete[] arr;
                    cout << "Tree created from array successfully!" << endl;
                }
                break;
                
            case 0:
                cout << "Exiting program. Goodbye!" << endl;
                break;
                
            default:
                cout << "Invalid choice! Please try again." << endl;
        }
        
    } while (choice != 0);
    
    return 0;
}