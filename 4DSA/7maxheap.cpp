#include <iostream>
using namespace std;

class MaxHeap {
    int heap[100];
    int size;

public:
    MaxHeap() {
        size = 0;
    }

    void insert(int value) {
        size++;
        int index = size;
        heap[index] = value;

        while (index > 1 && heap[index] > heap[index / 2]) {
            swap(heap[index], heap[index / 2]);
            index = index / 2;
        }
    }

    void display() {
        if (size == 0) {
            cout << "Heap is empty.\n";
            return;
        }
        cout << "Max Heap: ";
        for (int i = 1; i <= size; i++) {
            cout << heap[i] << " ";
        }
        cout << endl;
    }

    void deleteMax() {
        if (size == 0) {
            cout << "Heap is empty. Cannot delete.\n";
            return;
        }

        cout << "Deleted element: " << heap[1] << endl;
        heap[1] = heap[size];
        size--;
        heapifyDown(1);
    }

    void deleteElement(int value) {
        int index = -1;

        for (int i = 1; i <= size; i++) {
            if (heap[i] == value) {
                index = i;
                break;
            }
        }

        if (index == -1) {
            cout << "Element not found in heap.\n";
            return;
        }

        cout << "Deleted element: " << heap[index] << endl;
        heap[index] = heap[size];
        size--;

        // Restore heap (heapify up or down depending on new value)
        if (index > 1 && heap[index] > heap[index / 2])
            heapifyUp(index);
        else
            heapifyDown(index);
    }

private:
    void heapifyDown(int i) {
        while (i <= size) {
            int left = 2 * i;
            int right = 2 * i + 1;
            int largest = i;

            if (left <= size && heap[left] > heap[largest])
                largest = left;
            if (right <= size && heap[right] > heap[largest])
                largest = right;

            if (largest != i) {
                swap(heap[i], heap[largest]);
                i = largest;
            } else {
                break;
            }
        }
    }

    void heapifyUp(int i) {
        while (i > 1 && heap[i] > heap[i / 2]) {
            swap(heap[i], heap[i / 2]);
            i = i / 2;
        }
    }
};

int main() {
    MaxHeap h;
    int choice, value;

    while (true) {
        cout << "\n1. Insert\n2. Display\n3. Delete Max\n4. Delete Any Element\n5. Exit\nEnter choice: ";
        cin >> choice;

        switch (choice) {
            case 1:
                cout << "Enter value to insert: ";
                cin >> value;
                h.insert(value);
                break;
            case 2:
                h.display();
                break;
            case 3:
                h.deleteMax();
                break;
            case 4:
                cout << "Enter value to delete: ";
                cin >> value;
                h.deleteElement(value);
                break;
            case 5:
                exit(0);
            default:
                cout << "Invalid choice.\n";
        }
    }

    return 0;
}
