#include <iostream>
using namespace std;

class Deque {
private:
    int* arr;
    int front;
    int rear;
    int capacity;
    
public:
    Deque(int size) {
        capacity = size;
        arr = new int[capacity];
        front = -1;
        rear = -1;
    }

    // Check if the deque is full
    bool isFull() {
        return (front == 0 && rear == capacity - 1) || (front == rear + 1);
    }

    // Check if the deque is empty
    bool isEmpty() {
        return front == -1;
    }

    // Insert at front
    void insertFront(int x) {
        if (isFull()) {
            cout << "Overflow! Deque is full.\n";
            return;
        }

        if (front == -1) {
            front = rear = 0;
        } else if (front == 0) {
            front = capacity - 1;
        } else {
            front--;
        }

        arr[front] = x;
    }

    // Insert at rear
    void insertRear(int x) {
        if (isFull()) {
            cout << "Overflow! Deque is full.\n";
            return;
        }

        if (front == -1) {
            front = rear = 0;
        } else if (rear == capacity - 1) {
            rear = 0;
        } else {
            rear++;
        }

        arr[rear] = x;
    }

    // Delete from front
    void deleteFront() {
        if (isEmpty()) {
            cout << "Underflow! Deque is empty.\n";
            return;
        }

        if (front == rear) {
            front = rear = -1;
        } else if (front == capacity - 1) {
            front = 0;
        } else {
            front++;
        }
    }

    // Delete from rear
    void deleteRear() {
        if (isEmpty()) {
            cout << "Underflow! Deque is empty.\n";
            return;
        }

        if (front == rear) {
            front = rear = -1;
        } else if (rear == 0) {
            rear = capacity - 1;
        } else {
            rear--;
        }
    }

    // Get the front element
    // int getFront() {
    //     if (isEmpty()) {
    //         cout << "Deque is empty.\n";
    //         return -1;
    //     }
    //     return arr[front];
    // }

    // // Get the rear element
    // int getRear() {
    //     if (isEmpty()) {
    //         cout << "Deque is empty.\n";
    //         return -1;
    //     }
    //     return arr[rear];
    // }

    // Display the elements of the deque
    void display() {
        if (isEmpty()) {
            cout << "Deque is empty.\n";
            return;
        }
        
        int i = front;
        cout<<"the dequeue is: ";
        while (i != rear) {
            cout << arr[i] << " ";
            i = (i + 1) % capacity;
        }
        cout << arr[rear] << endl;
    }

    ~Deque() {
        delete[] arr;
    }
};

int main() {
    int capacity;
    cout<<"enter capacity: ";
    cin>>capacity;
    cout<<endl;
    Deque dq(capacity);

    int choice,data;
    while(1){
        cout<<"1.insert front"<<endl;
        cout<<"2.insert rear"<<endl;
        cout<<"3.delete front"<<endl;
        cout<<"4.delete rear"<<endl;
        cout<<"5.display queue"<<endl;
        cout<<"6.Exit"<<endl;
        cout<<"enter choice:- ";
        cin>>choice;
        switch(choice){
            case 1:
                cout<<"enter element to insert: ";
                cin>>data;
                dq.insertFront(data);
            case 2:
                cout<<"enter element to insert: ";
                cin>>data;
                dq.insertRear(data);
            case 3:
                dq.deleteFront();
            case 4:
                dq.deleteRear();
            case 5:
                dq.display();
            case 6:
                exit(0);
            default:
                cout<<"invalid choice!"<<endl;
        }
    }

    // dq.insertRear(10);
    // dq.insertRear(20);
    // dq.insertFront(30);
    // dq.insertFront(40);
    // dq.insertRear(50);
    
    // cout << "Deque after insertions: ";
    // dq.display();

    // dq.deleteFront();
    // cout << "Deque after deleting from front: ";
    // dq.display();

    // dq.deleteRear();
    // cout << "Deque after deleting from rear: ";
    // dq.display();

    // cout << "Front element: " << dq.getFront() << endl;
    // cout << "Rear element: " << dq.getRear() << endl;

    return 0;
}

