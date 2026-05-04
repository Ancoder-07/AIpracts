#include <iostream> 
#include <vector> 
#include <queue> 
#include <stack> 
using namespace std; 
// Recursive function for full BFS traversal 
void bfs_rec(vector<int> adj[], vector<int> &visit, queue<int> &q, vector<int> &ans) 
{ 
if (q.empty()) { 
return; 
} 
int ele = q.front(); 
q.pop(); 
    ans.push_back(ele); 
     
    // Visit all unvisited neighbors 
    for (int i = 0; i < adj[ele].size(); i++) { 
        int neighbor = adj[ele][i]; 
        if (!visit[neighbor]) { 
            visit[neighbor] = 1; 
            q.push(neighbor); 
        } 
    } 
    bfs_rec(adj, visit, q, ans); 
} 
// Function to initiate full BFS traversal 
void BFS(vector<int> adj[], int n) { 
    vector<int> visit(n + 1, 0); // Tracks visited nodes (1-based indexing) 
    queue<int> q; 
    vector<int> ans; 
     
    for (int i = 1; i <= n; i++) { 
        if (visit[i] == 0) { 
            visit[i] = 1; 
            q.push(i); 
            bfs_rec(adj, visit, q, ans); 
        } 
    } 
    cout << "BFS Traversal: "; 
    for (int i = 0; i < ans.size(); i++) { 
        cout << ans[i] << " "; 
    } 
    cout << "\n"; 
} 
 
// Recursive function for BFS specific node search 
void bfs_rec_search(vector<int> adj[], vector<int> &visit, queue<int> &q, 
vector<int> &ans, int &found, int target) { 
    if (q.empty()) { 
        return; 
    } 
    int ele = q.front(); 
    q.pop(); 
    ans.push_back(ele); 
    if (ele == target) { 
        found = 1; 
        return; // Stop searching once target is found 
    } 
    for (int i = 0; i < adj[ele].size(); i++) { 
        int neighbor = adj[ele][i]; 
        if (!visit[neighbor]) { 
            visit[neighbor] = 1; 
            q.push(neighbor); 
        } 
        if (found == 1) { 
            break; 
        } 
    } 
    if (found != 1) { 
        bfs_rec_search(adj, visit, q, ans, found, target); 
    } 
} 
 
// Function to initiate BFS search for a specific node 
void BFS_Search(vector<int> adj[], int n, int target) { 
    vector<int> visit(n + 1, 0); 
    queue<int> q; 
    vector<int> ans; 
    int found = 0; 
    for (int i = 1; i <= n; i++) { 
        if (visit[i] == 0) { 
            visit[i] = 1; 
            q.push(i); 
            bfs_rec_search(adj, visit, q, ans, found, target); 
        } 
        if (found == 1) { 
            break; 
        } 
    } 
    if (found == 1) { 
        cout << "\n[SUCCESS] Node " << target << " found using BFS!\n"; 
        cout << "Path taken to find node " << target << " is: "; 
        for (int i = 0; i < ans.size(); i++) { 
            cout << ans[i] << " "; 
        } 
        cout << "\n"; 
    } else { 
        cout << "\n[ERROR] Node " << target << " does not exist in the graph.\n"; 
    } 
} 
// Recursive function for full DFS traversal 
void dfs_rec(vector<int> adj[], vector<int> &visit, stack<int> &st, vector<int> &ans) 
{ 
    if(st.empty()) return; 
     
    int n = st.top(); 
    st.pop(); 
    ans.push_back(n); 
    // Visit all unvisited neighbors 
    for (int i = 0; i < adj[n].size(); i++) { 
        int neighbor = adj[n][i]; 
        if (visit[neighbor] == 0) { 
            visit[neighbor] = 1; 
            st.push(neighbor); 
            dfs_rec(adj, visit, st, ans); 
        } 
    } 
} 
// Recursive function for DFS specific node search 
void dfs_rec_search(vector<int> adj[], vector<int> &visit, stack<int> &st, 
vector<int> &ans, int &found, int target) { 
    if(st.empty()) return; 
    int n = st.top(); 
    st.pop(); 
    ans.push_back(n); 
    if (n == target) { 
        found = 1; 
        return; // Stop searching once target is found 
    } 
 
    for (int i = 0; i < adj[n].size(); i++) { 
        int neighbor = adj[n][i]; 
        if (visit[neighbor] == 0) { 
            visit[neighbor] = 1; 
            st.push(neighbor); 
            dfs_rec_search(adj, visit, st, ans, found, target); 
            if (found == 1) { 
                break; 
            } 
        } 
    } 
} 
// Function to initiate DFS search for a specific node 
void DFS_Search(vector<int> adj[], int n, int target) { 
    vector<int> ans; 
    vector<int> visit(n + 1, 0); 
    stack<int> st; 
    int found = 0; 
    for (int i = 1; i <= n; i++) { 
        if (visit[i] == 0) { 
            visit[i] = 1; 
            st.push(i); 
            dfs_rec_search(adj, visit, st, ans, found, target); 
        } 
        if (found == 1) { 
            break; 
        } 
    } 
     
    if (found == 1) { 
        cout << "\n[SUCCESS] Node " << target << " found using DFS!\n"; 
        cout << "Path taken to find node " << target << " is: "; 
        for (int i = 0; i < ans.size(); i++) { 
            cout << ans[i] << " "; 
        } 
        cout << "\n"; 
    } else { 
        cout << "\n[ERROR] Node " << target << " does not exist in the graph.\n"; 
    } 
} 
// Function to initiate full DFS traversal 
void DFS(vector<int> adj[], int n) { 
    vector<int> ans; 
    vector<int> visit(n + 1, 0); 
    stack<int> st; 
    for (int i = 1; i <= n; i++) { 
        if (visit[i] == 0) { 
            visit[i] = 1; 
            st.push(i); 
            dfs_rec(adj, visit, st, ans); 
        } 
    } 
    cout << "DFS Traversal: "; 
    for (int i = 0; i < ans.size(); i++) { 
        cout << ans[i] << " "; 
    } 
    cout << "\n"; 
} 
// MAIN DRIVER FUNCTION 
int main() { 
    int n, edge, u, v; 
    cout << "Let's build your graph!\n"; 
    cout << "\nEnter the total number of nodes (e.g., 5): "; 
    cin >> n; 
     
    // Create an adjacency list to represent the graph 
    vector<int> adj[n + 1];  
     
    cout << "Enter the total number of connections (edges) between these nodes: "; 
    cin >> edge; 
     
    cout << "\n--- Define Connections ---\n"; 
    cout << "Nodes are numbered from 1 to " << n << ".\n"; 
    cout << "If Node 1 connects to Node 2, enter '1 2' separated by a space.\n"; 
     
    for (int i = 0; i < edge; i++) { 
        cout << "Connection " << i + 1 << ": "; 
        cin >> u >> v; 
         
        // Because its an undirected graph, add the connection both ways 
        adj[u].push_back(v); 
        adj[v].push_back(u); 
    } 
 
    // Display the structured graph to the user 
    cout << "\n=========================================\n"; 
    cout << "Your Graph Structure (Adjacency List):\n"; 
    cout << "=========================================\n"; 
    for (int i = 1; i < n + 1; i++) { 
        cout << "Node " << i << " is connected to -> "; 
        if (adj[i].empty()) cout << "(none)"; 
        for (int j = 0; j < adj[i].size(); j++) { 
            cout << adj[i][j] << " "; 
        } 
        cout << "\n"; 
    } 
 
    // Show initial full traversals 
    cout << "\n=========================================\n"; 
    cout << "Full Graph Traversals:\n"; 
    cout << "=========================================\n"; 
    BFS(adj, n); 
    DFS(adj, n); 
 
    // Interactive Menu 
    while (true) { 
        int node, ch; 
        cout << "\n========================================="; 
        cout << "\n              SEARCH MENU                "; 
        cout << "\n========================================="; 
        cout << "\nWhich node do you want to find? (1 to " << n << "): "; 
        cin >> node; 
         
        cout << "\nChoose Search Method:"; 
        cout << "\n  1. Breadth-First Search (BFS)"; 
        cout << "\n  2. Depth-First Search (DFS)"; 
        cout << "\n  3. Exit Program"; 
        cout << "\nChoice: "; 
        cin >> ch; 
         
        switch (ch) { 
            case 1: 
                BFS_Search(adj, n, node); 
                break; 
            case 2: 
                DFS_Search(adj, n, node); 
                break; 
            case 3: 
                cout << "\nExiting program. Goodbye!\n"; 
                exit(0); 
            default: 
                cout << "\n[ERROR] Invalid choice. Please enter 1, 2, or 3.\n"; 
        } 
    } 
    return 0; 
} 