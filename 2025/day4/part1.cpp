#include <bits/stdc++.h>

using namespace std;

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


int main(){
    fstream file{"input.txt"};
    string line;

    vector<string> grid;

    while (getline(file, line)){
        grid.push_back(line);
    }

    int accessible_count = 0;
    for (int i = 0; i < grid.size(); i++){
        for (int j = 0; j < grid.at(0).size(); j++){
            if (grid.at(i).at(j) == '@' && accessible(grid, i, j)){
                accessible_count++;}
        }
    }
    cout << accessible_count << endl;

    return 0;
}