// Problem: Search Insert Position
// Difficulty: Easy
// Topics: Array, Binary Search
// LeetCode:https://leetcode.com/problems/search-insert-position/
// Solved:2026-12-31 
#include<iostream>
#include<vector>
using namespace std;
int searchInsert(vector<int>& nums, int target) {
    int start=0,end=nums.size()-1;
    while(start<=end){
        int mid=start+(end-start)/2;
        if (nums[mid]==target){
            return mid;
        }
        else if (nums[mid]<target){
            start =mid+1;
        }
        else if (nums[mid]>target){
            end=mid-1;
        }
    }
    return start;
    }    
int main(){
vector<int>nums={1,3,5,6};//target 5,2,7
cout<<searchInsert(nums,5)<<endl;
cout<<searchInsert(nums,2)<<endl;
cout<<searchInsert(nums,7)<<endl;

    return 0;
}
