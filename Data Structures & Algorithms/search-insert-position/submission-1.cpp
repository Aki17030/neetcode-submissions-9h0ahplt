class Solution {
public:
    int BS(int low,int high,vector<int>& nums, int target){
        while(low<=high){
            int mid=low+(high-low)/2;
            if(nums[mid]==target){
                return mid;
            }else if(nums[mid]<target){
                low=mid+1;
            }else{
                high=mid-1;
            }
        }
        return low;
    }
    int searchInsert(vector<int>& nums, int target) {
        int low=0;
        int high=nums.size()-1;
        return BS(low,high,nums,target);
    }
};