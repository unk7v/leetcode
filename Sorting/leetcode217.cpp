// Problem: Contains Duplicate
// Difficulty: Easy
// Topics:Array,Hash Table,Sorting
// LeetCode: https://leetcode.com/problems/contains-duplicate
// Solved: 2027-01-01

// Your C++ solution goes below
#include<iostream>
#include<vector>
#include <algorithm>
using namespace std;
 bool containsDuplicate(vector<int>& nums) {
 sort(nums.begin(),nums.end());
  for (size_t  i=0;i+1<nums.size();++i){
    if (nums[i]==nums[i+1]){
        return true;
    }
}
return false;
    }
int main(){
vector<int>nums={1,2,3,1};
vector<int> nums1 = {1, 2, 3, 4};
vector<int> nums2 = {1, 1, 1, 3, 3, 4, 3, 2, 4, 2};
cout<<containsDuplicate(nums)<<endl;
cout<<containsDuplicate(nums1)<<endl;
cout<<containsDuplicate(nums2)<<endl;
    return 0;
}
