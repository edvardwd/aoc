#include <bits/stdc++.h>

using namespace std;


int main(){
    string line;
    fstream file{"input.txt"};

    int joltage_sum = 0;
    
    while (getline(file, line)){
        char highest = 0, second_highest = 0;
        for (int i = 0; i < line.length(); i++){
            if (line.at(i) > second_highest){
                second_highest = line.at(i);
            }
            if (i == line.length() - 1) continue;

            if (line.at(i) > highest){
                highest = line.at(i);
                second_highest = line.at(i + 1);
            }
        }
        
        joltage_sum += stoi(string{highest, second_highest});
    }
    cout << joltage_sum << endl;

    return 0;
}