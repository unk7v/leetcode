// Problem:  Reverse Integer
// Difficulty: Medium
// Topics: math
// LeetCode: https://leetcode.com/problems/reverse-integer/
// Solved: 2027-01-01

#include<iostream>
using namespace std;
int reverse(int x) {
        int result = 0;

        while (x != 0) {
            int digit = x % 10;
            x /= 10;
            if (result > INT_MAX / 10 ||
                (result == INT_MAX / 10 && digit > 7)) {
                return 0;
            }

            if (result < INT_MIN / 10 ||
                (result == INT_MIN / 10 && digit < -8)) {
                return 0;
            }

            result = result * 10 + digit;
        }

        return result;
    
    }
int main(){
cout<<reverse(1215)<<endl;
cout<<reverse(-356)<<endl;
cout<<reverse(256)<<endl;


    return 0;
}