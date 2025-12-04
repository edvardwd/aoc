#include <bits/stdc++.h>

using namespace std;
using vii = array<int, 2>;

set<vii> PAPER_CACHE;


bool accessible(const vector<string>& grid, int row, int col){
    int neighbor_count = 0;
    // Check above
    if (row - 1 >= 0){
        if (grid.at(row-1).at(col) == '@') neighbor_count++;
        if (col - 1 >= 0 && grid.at(row-1).at(col-1) == '@') neighbor_count++;
        if (col + 1 < grid.at(row-1).size() && grid.at(row-1).at(col+1) == '@') neighbor_count++;
    }
    // Check below
    if (row + 1 < grid.size()){
        if (grid.at(row+1).at(col) == '@') neighbor_count++;
        if (col - 1 >= 0 && grid.at(row+1).at(col-1) == '@') neighbor_count++;
        if (col + 1 < grid.at(row+1).size() && grid.at(row+1).at(col+1) == '@') neighbor_count++;
    }
    // Sides
    if (col + 1 < grid.at(row).size() && grid.at(row).at(col+1) == '@') neighbor_count++;
    if (col - 1 >= 0 && grid.at(row).at(col-1) == '@') neighbor_count++;

    return neighbor_count < 4;
}

int clean(vector<string>& grid){
    int papers_cleaned = 0;
    set<vii> to_clean;

    for (auto [row, col] : PAPER_CACHE){
        if (accessible(grid, row, col)){
            to_clean.insert({row, col});
        }
    }
    for (auto [row, col] : to_clean){
        PAPER_CACHE.erase({row, col});
        grid.at(row).at(col) = 'x';
        papers_cleaned++;
    }
    return papers_cleaned;
}


int main(){
    fstream file{"input.txt"};
    string line;

    vector<string> grid;

    while (getline(file, line)){
        grid.push_back(line);
    }

    for (int i = 0; i < grid.size(); i++){
        for (int j = 0; j < grid.at(0).size(); j++){
            if (grid.at(i).at(j) == '@') PAPER_CACHE.insert({i, j});
        }
    }
    
    bool finished = false;
    int removed = 0;

    while (!finished){
        int newly_removed = clean(grid);
        removed += newly_removed;

        finished = !static_cast<bool>(newly_removed);
    }
    cout << removed << endl;

    return 0;
}