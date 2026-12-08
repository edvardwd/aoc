#include <bits/stdc++.h>
#include <cstdio>
#include <fstream>
#include <stdexcept>

using namespace std;

string gen_pw(string seed, int start, int len) {
  string pw = seed;

  int N = 1;
  while (pw.length() < start + len) {
    // append N chars in reverse order from N
    for (int i = 2 * (N - 1); i >= N - 1; i--) {
      pw += pw.at(i);
    }
    // cout << "N: " << N << "\t pw: " << pw << endl;
    N++;
  }
  return pw.substr(start - 1, len);
}

int main() {
  const string INPUT_FILE_NAME = "input.txt";
  fstream fs{INPUT_FILE_NAME};
  string line, seed;
  int pw_start, pw_len;

  if (!fs.is_open()) {
    throw runtime_error("Error opening file " + INPUT_FILE_NAME + "\n");
  }

  while (getline(fs, line)) {
    stringstream ss{line};
    string content;
    getline(ss, content, ':');

    if (content == "Seed") {
      ss >> seed;
    } else if (content == "Password start") {
      ss >> pw_start;
    } else if (content == "Password length") {
      ss >> pw_len;
    } else {
      throw runtime_error("This should not happen.\n");
    }
  }

  string ans = gen_pw(seed, pw_start, pw_len);
  cout << ans << endl;

  return 0;
}
