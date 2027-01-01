// Problem:Search in Rotated Sorted Array
// Difficulty:Medium
// Topics: Array, Binary search
// LeetCode: https://leetcode.com/problems/search-in-rotated-sorted-array/
// Solved: 2027-01-01
#include<iostream>
#include <vector>
using namespace std;
int search(vector<int>& nums, int target) {
int start=0,end=nums.size()-1;
while (start<=end)
{
int mid=start+(end-start)/2;
if (nums[mid]==target){
    return mid;
}
if (nums[start]<=nums[mid]){
    if (nums[start]<=target&& target<=nums[mid]){
        end=mid-1;
    }
    else{
        start =mid+1;
    }

}
else{
    if(nums[mid]<=target && target<=nums[end]){
        start=mid+1;
    }
    else{
        end=mid-1;
    }
}
}

return -1;
        
    }

int main(){
vector<int> num1={4,5,6,7,0,1,2};//target is 0 output will be 4
vector<int> num2{4,5,6,7,0,1,2};//target is 3 output will be -1
vector<int> num3{3,1};//target is 0 output will be -1
cout<<search(num1,0)<<endl;
cout<<search(num2,3)<<endl;
cout<<search(num3,1)<<endl;
    return 0;
}