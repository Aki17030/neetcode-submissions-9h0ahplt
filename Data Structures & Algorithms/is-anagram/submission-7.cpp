class Solution {
public:
    bool isAnagram(string s, string t) {
        if(s.size()!=t.size()) return false;
        unordered_map<int,int> mp;
        for(auto elem : s){
            mp[elem]++;
        }
        for(auto elem: t){
            mp[elem]--;
        }
        for(auto elem : mp){
            if(elem.second>0){
                return false;
            }
        }
        return true;
    }
};


        // if(s.size()!=t.size()) return false;
        // unordered_map<char,int> mp;
        // for(auto elem: s){
        //     mp[elem]++;
        // }
        // for(auto elem:t){
        //     mp[elem]--;
        // }
        // for(auto elem: mp){
        //     if(elem.second>0) return false;
        // }
        // return true;