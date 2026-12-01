class Solution {
public:
    bool searchMatrix(vector<vector<int>>& matrix, int target) {
        int low=0;
        int high=(matrix[0].size()*matrix.size())-1;
        int rows=matrix.size();//3
        int cols=matrix[0].size();//4
        while(low<=high){
            int mid = low + (high-low)/2;
            int row= mid/cols;// integer divison 6/4 = 1 
            int col=mid%cols;// the remainder is 6%4 is 2
            int value=matrix[row][col];
            if(value==target) return true;
            else if(value>target){
                high=mid-1;
            }else{
                low=mid+1;
            }
        }
        return false;
    }
};
