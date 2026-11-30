class MyHashMap {
private:
    vector<pair<int,int>> table; 
public:
    MyHashMap() {
        table.resize(1000001,{-1,-1});
    }
    
    void put(int key, int value) {
        if(key>=0 and key < table.size()){
            table[key].second=value;
        }
    }
    
    int get(int key) {
        if(key>=0 and key < table.size()){
            return table[key].second;
        }
        return -1;
    }
    
    void remove(int key) {
        if(key>=0 and key < table.size()){
            table[key].second=-1;
            table[key].first=-1;
        }
    }
};

/**
 * Your MyHashMap object will be instantiated and called as such:
 * MyHashMap* obj = new MyHashMap();
 * obj->put(key,value);
 * int param_2 = obj->get(key);
 * obj->remove(key);
 */