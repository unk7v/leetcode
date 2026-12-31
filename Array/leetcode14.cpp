// Problem: Longest Common Prefix
// Difficulty: Easy
// Topics:Array,String,Trie
// LeetCode:https://leetcode.com/problems/longest-common-prefix/
// Solved: 2026-12-31

// Your C++ solution goes below
#include<iostream>
#include<vector>
using namespace std;
 string longestCommonPrefix(vector<string>& strs) {
    int start=0,end=strs.size()-1;
    string valueofstr="""",valueofstr2="""";
    vector<char>ans;

    while (start<=end)
    {
        valueofstr=strs[start];
        valueofstr2=strs[end];
        for (int i=0;i<valueofstr.size();i++){
            if (valueofstr2==valueofstr){
                ans.push_back(valueofstr2);
                start+=1;
                end-=1;
            }
            start+=1;
            end-=1;

        }

    }
    return ans;
        
    }
    int main(){
vector <string> str1={"flower","flow","flight"};
vector <string> str2={"dog","racecar","car"};
cout<<longestCommonPrefix(str1)<<endl;
cout<<longestCommonPrefix(str2)<<endl;



        return 0;
    }