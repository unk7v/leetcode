// Problem: Two Sum
// Difficulty: Easy
// Topics:Array,Hash Table
// LeetCode:https://leetcode.com/problems/two-sum/
// Solved: 2027-01-01

#include<iostream>
#include<vector>
#include<unordered_map>
using namespace std;
vector<int> twoSum(vector<int>& nums, int target) {
    unordered_map<int,int>m;
    vector<int>ans;
    for (int i=0;i<nums.size();i++){
        int first=m[i];
        int second=target-first;
        if (m.find(second)!=m.end()){
            ans.push_back(i);
            ans.push_back(m[second]);
            break;
        }
        m[first]=i;
    }
    return ans;
       
    }
int main(){

}