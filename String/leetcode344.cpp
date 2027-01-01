// Problem: Reverse String
// Difficulty: Easy
// Topics: Two Pointers,String
// LeetCode: https://leetcode.com/problems/reverse-string/
// Solved: 2027-01-01

// Your C++ solution goes below
#include<iostream>
#include<vector>
using namespace std;
void reverseString(vector<char>& s) {
    int start=0,end=s.size()-1;
    while (start<end)
    {
        swap(s[start],s[end]);
        start++;
        end--;
    }
    // for (char c:s){
    //     cout<<c<<" ";
    // }
    
    
}
int main(){
// vector<char> s = {'h', 'e', 'l', 'l', 'o'};
// vector<char> s2 = {'H', 'a', 'n', 'n', 'a', 'h'};
// reverseString(s);
// cout<<endl;
// reverseString(s2);

    return 0;
}

