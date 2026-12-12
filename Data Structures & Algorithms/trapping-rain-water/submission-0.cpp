class Solution {
public:
    int trap(vector<int>& height) {
        vector<int> lmx;
        int n = height.size();
        lmx.resize(n,0);
        lmx[0]=height[0];
        // lmx=[0,2,2,3,3,3,3,3,3,3]
        // the key realisation was that current_left_max is always one step behind.
        for(int i = 1; i < n;i++){
            lmx[i] = max(lmx[i-1], height[i]);
        }
        // #rmx=[3,3,3,3,3,3,3,3,2,1]
        vector<int> rmx;
        rmx.resize(n,0);
        rmx[n-1] = height[n-1];
        // rmx[n-1]=0;
        //similarly here its also one step behind
        for(int i = n-2;i>=0;i--){
            rmx[i] = max(rmx[i+1], height[i]);
        }
        //hahah now just a simple formula can solve this "hard question"
        int total=0;
        for(int i = 0; i < n; i++){
            //insted hunt negative numbers. 
            int num = min(rmx[i],lmx[i])-height[i];
            if(num>=0){
                total+=num;
            }
        
        }
        return total;
    }
};
