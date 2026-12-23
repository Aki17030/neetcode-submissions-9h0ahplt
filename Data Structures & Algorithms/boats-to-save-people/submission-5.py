class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people.sort()
        heavy=len(people)-1
        light=0
        boat=0
        while light<=heavy:
            if people[heavy]+people[light]<=limit:
                light+=1
                heavy-=1
                boat+=1
            else:
                heavy-=1
                boat+=1
        return boat


       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
        # people.sort()
        # i=0
        # j=len(people)-1
        # boats=0
        # while i<=j:
        #     if people[i]+people[j] <= limit:
        #         i+=1
        #     j-=1
        #     boats+=1
        # return boats
    # int numRescueBoats(vector<int>& people, int limit) {
    #     sort(people.begin(),people.end());
    #     int i=0;
    #     int j=people.size()-1;
    #     int boats=0;
    #     while(i<=j){
    #         if(people[i]+people[j]<=limit){
    #             i++;
    #         }
    #         j--; // we decrese the value of end pointer.
    #         boats++;
    #     }
    #     return boats;