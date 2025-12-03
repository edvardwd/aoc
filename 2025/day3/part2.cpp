#include <bits/stdc++.h>

using ll = long long;

using namespace std;


pair<ll, char> find_highest(const string& numbers, int start_index, int end_index){
    auto res = max_element(numbers.begin() + start_index, numbers.begin() + end_index + 1);
    return {distance(numbers.begin(), res), *res}; // returns index and value as a pair
}


int main(){
    string line;
    fstream file{"input.txt"};

    ll joltage_sum = 0;

    while (getline(file, line)){
        string chosen;
        int lft = 0; int rgt = line.length() - 12;
        
        while (lft < rgt && chosen.length() < 12){
            auto [index, value] = find_highest(line, lft, rgt);
            chosen += value;
            
            lft = index + 1;
            rgt++;
        }
        if (chosen.length() < 12){
            for (int i = lft; i < line.length(); i++) chosen += line.at(i);
        }

        joltage_sum += stoll(chosen);
    }
    cout << joltage_sum << endl;

    return 0;
}