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

    bool isFull() {
        return (front == 0 && rear == capacity - 1) || (front == rear + 1);
    }

    bool isEmpty() {
        return front == -1;
    }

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

    void display() {
        if (isEmpty()) {
            cout << "Deque is empty.\n";
            return;
        }
        
        int i = front;
        cout<<"The dequeue is: ";
        while (i != rear) {
            cout << arr[i] << " ";
            i = (i + 1) % capacity;
        }
        cout << arr[rear] << endl<<endl;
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
                cout<<"enter element to insert at front: ";
                cin>>data;
                dq.insertFront(data);
                break;
            case 2:
                cout<<"enter element to insert at rear: ";
                cin>>data;
                dq.insertRear(data);
                break;
            case 3:
                dq.deleteFront();
                break;
            case 4:
                dq.deleteRear();
                break;
            case 5:
                dq.display();
                break;
            case 6:
                exit(0);
            default:
                cout<<"invalid choice!"<<endl;
        }
    }
    return 0;
}

