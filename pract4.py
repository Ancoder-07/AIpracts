import time 
 
class NQueensCSP: 
    def __init__(self, n): 
        self.n = n 
        self.solutions = [] 
 
        if n <= 0: 
            return 
 
        # Branch and Bound constraint arrays 
        self.cols      = [False] * n 
        self.main_diag = [False] * (2 * n - 1) 
        self.anti_diag = [False] * (2 * n - 1) 
 
        # Initialize empty board 
        self.board = [['.' for _ in range(n)] for _ in range(n)] 
 
    def solve(self): 
        if self.n > 0: 
            self._backtrack(0) 
        return self.solutions 
 
    def _backtrack(self, row): 
        # Base case: all queens placed successfully 
        if row == self.n: 
            snapshot = [''.join(r) for r in self.board] 
            self.solutions.append(snapshot) 
            return 
 
        for col in range(self.n): 
            md_idx = row - col + self.n - 1 
            ad_idx = row + col 
 
            # Branch and Bound: prune if any constraint is violated 
            if self.cols[col] or self.main_diag[md_idx] or self.anti_diag[ad_idx]: 
                continue 
 
            # Place queen 
            self.board[row][col] = 'Q' 
            self.cols[col]          = True 
            self.main_diag[md_idx]  = True 
            self.anti_diag[ad_idx]  = True 
 
            # Recurse to next row 
            self._backtrack(row + 1) 
 
            # Backtrack: remove queen and unmark constraints 
            self.board[row][col] = '.' 
            self.cols[col]          = False 
            self.main_diag[md_idx]  = False 
            self.anti_diag[ad_idx]  = False 
 
def print_board(solution): 
    for row in solution: 
        print(' '.join(row)) 
    print() 
 
def run_tests(): 
    print("--- N-Queens CSP: Branch & Bound + Backtracking ---") 
    print("Running comprehensive test cases...\n") 
 
    test_cases = [ 
        (1,  1),    # Trivial base case 
        (2,  0),    # Impossible 
        (3,  0),    # Impossible 
        (4,  2),    # Smallest valid non-trivial case 
        (8,  92),   # Classic 8-Queens benchmark 
        (10, 724),  # Larger board — proves pruning efficiency 
    ] 
 
    all_passed = True 
 
    for i, (n, expected) in enumerate(test_cases): 
        start = time.time() 
        solver = NQueensCSP(n) 
        results = solver.solve() 
        elapsed = (time.time() - start) * 1000  # ms 
 
        actual = len(results) 
        passed = actual == expected 
        if not passed: 
            all_passed = False 
 
        status = "PASS" if passed else "FAIL" 
        print(f"Test Case {i+1} [N={n:2d}]: " 
              f"Expected={expected:<4} | Actual={actual:<4} | " 
              f"Status: {status} | Time: {elapsed:6.2f} ms") 
 
    print(f"\nOverall Test Result: "
      f"{'ALL TESTS PASSED SUCCESSFULLY' if all_passed else 'SOME TESTS FAILED'}")
 
    # Visual proof for N=4 
    print("\nVisual Proof (First solution for N=4):") 
    visual_solver = NQueensCSP(4) 
    visual_results = visual_solver.solve() 
    if visual_results: 
        print_board(visual_results[0]) 
 
if __name__ == "__main__": 
    run_tests()