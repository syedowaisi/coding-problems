#include <iostream>
#include <climits>

using namespace std;

// Class for Priority Queue
class PriorityQueue {
private:
    int* arr;
    int size;
    int capacity;

public:
    // Constructor
    PriorityQueue(int capacity) {
        this->capacity = capacity;
        size = 0;
        arr = new int[capacity];
    }

    // Insert element into the priority queue
    void insert(int value) {
        if (size == capacity) {
            cout << "Priority Queue is full!" << endl;
            return;
        }
    
        // Insert the value at the end of the array
        arr[size] = value;
        size++;
    
        // Now shift elements to maintain the descending order (from largest to smallest)
        int i = size - 1;
        while (i > 0 && arr[i] > arr[i - 1]) {
            // Swap the current element with the previous one to maintain order
            swap(arr[i], arr[i - 1]);
            i--;
        }
    }
    // void insert(int value) {
    //     if (size == capacity) {
    //         cout << "Priority Queue is full!" << endl;
    //         return;
    //     }
    //     arr[size] = value;
    //     size++;
    // }

    // Delete element from the priority queue (remove maximum)
    void pop() {
        if (size == 0) {
            cout << "Priority Queue is empty!" << endl;
            return;
        }
        for(int i=0;i<size;i++){
            arr[i]=arr[i+1];
        }
        size--;
        
        // // Find the maximum element
        // int maxIndex = 0;
        // for (int i = 1; i < size; i++) {
        //     if (arr[i] > arr[maxIndex]) {
        //         maxIndex = i;
        //     }
        // }
        
        // Remove the maximum element by swapping it with the last element
        // arr[maxIndex] = arr[size - 1];
        // size--;
    }

    // Print the current elements of the priority queue
    void printQueue() {
        if (size == 0) {
            cout << "Priority Queue is empty!" << endl;
            return;
        }
        for (int i = 0; i < size; i++) {
            cout << arr[i] << " ";
        }
        cout << endl;
    }

    // Destructor
    ~PriorityQueue() {
        delete[] arr;
    }
};

int main() {
    // Create a Priority Queue of size 10
    int capacity;
    cout<<"enter capacity: ";
    cin>>capacity;
    cout<<endl;
    PriorityQueue pq(capacity);

    // Perform insertions
    pq.insert(10);
    pq.insert(30);
    pq.insert(20);
    pq.insert(40);

    // Display the priority queue
    cout << "Priority Queue after insertions: ";
    pq.printQueue();

    // Perform deletion (remove maximum)
    pq.pop();
    cout << "Priority Queue after deletion: ";
    pq.printQueue();

    return 0;
}
