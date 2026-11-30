class Solution {
public:
    int majorityElement(vector<int>& nums) {
        unordered_map<int,int> mp;
        for(auto elem : nums){
            mp[elem]++;
        }
        int majority=nums.size()/2; 
        for(auto elem : mp){
            if(elem.second>majority) return elem.first;
        }
        return 0; 
    }
};