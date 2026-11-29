class MyHashSet {
private:
    vector<bool> table;
public:
    MyHashSet() {
        table.resize(1000001,false);
    }
    
    void add(int key) {
        if(key>=0 && key <= 1000001){
            table[key]=true;
        }
    }
    
    void remove(int key) {
        if(key>=0 && key <= 1000001){
            table[key]=false;
        }
    }
    
    bool contains(int key) {
        if(key>=0 && key <= 1000001){
            return table[key];
        }else{
            return false;
        }
        
    }
};

/**
 * Your MyHashSet object will be instantiated and called as such:
 * MyHashSet* obj = new MyHashSet();
 * obj->add(key);
 * obj->remove(key);
 * bool param_3 = obj->contains(key);
 */