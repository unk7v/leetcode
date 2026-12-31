// Problem: Sqrt(x)
// Difficulty: Easy
// Topics: Math, Binary Search
// LeetCode: https://leetcode.com/problems/sqrtx/
// Solved: 2026-12-31
#include<iostream>
using namespace std;
int mySqrt(int x) {
    int start=0;
    long long end=x,ans=0;
    while (start<=end&&x!=0)
    {
     long long mid=start+(end-start)/2,square=mid*mid;
     if (square==x){
        return mid;
     }   
     else if (square>x){
        end = mid - 1;
     }
     else{
        ans=mid;
        start=mid+1;
     }
    }
    return ans;
    
}
int main(){
cout<<mySqrt(4)<<endl;//output will 2
cout<<mySqrt(8)<<endl;//output will 2

    return 0;
}