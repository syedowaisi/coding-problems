#include <iostream>
using namespace std;

class PriorityQueue {
private:
    int* arr;
    int size;
    int capacity;

public:
    PriorityQueue(int capacity) {
        this->capacity = capacity;
        size = 0;
        arr = new int[capacity];
    }

    void insert(int value) {
        if (size == capacity) {
            cout << "Priority Queue is full!" << endl;
            return;
        }
    
        arr[size] = value;
        size++;
    
        int i = size - 1;
        while (i > 0 && arr[i] > arr[i - 1]) {
            swap(arr[i], arr[i - 1]);
            i--;
        }
    }
    
    void pop() {
        if (size == 0) {
            cout << "Priority Queue is empty!" << endl;
            return;
        }
        cout<<"element deleted is:"<<arr[0]<<endl;
        for(int i=0;i<size;i++){
            arr[i]=arr[i+1];
        }
        size--;
    }

    void printQueue() {
        if (size == 0) {
            cout << "Priority Queue is empty!" << endl;
            return;
        }
        for (int i = 0; i < size; i++) {
            cout << arr[i] << " ";
        }
        cout << endl<<endl;
    }

    ~PriorityQueue() {
        delete[] arr;
    }
};

int main() {
    int capacity;
    cout<<"enter capacity: ";
    cin>>capacity;
    cout<<endl;
    PriorityQueue pq(capacity);
    
    int choice,data;
    while(1){
        cout<<"1.insert "<<endl;
        cout<<"2.delete "<<endl;
        cout<<"3.display queue"<<endl;
        cout<<"4.Exit"<<endl;
        cout<<"enter choice:- ";
        cin>>choice;
        switch(choice){
            case 1:
                cout<<"enter element to insert : ";
                cin>>data;
                pq.insert(data);
                break;
            case 2:
                pq.pop();
                break;
            case 3:
                pq.printQueue();
                break;
            case 4:
                exit(0);
            default:
                cout<<"invalid choice!"<<endl;
        }
    }
    return 0;
}
