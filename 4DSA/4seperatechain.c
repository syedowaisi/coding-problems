#include <stdio.h> 
#include <stdlib.h>
#include <time.h>

typedef struct Node {
    int data;
    struct Node* next;
} Node;

int hashFunction(int key) {
    return key % 47;
}

void separateChainingInsert(Node* table[], int key) {
    int index = hashFunction(key);
    Node* newNode = (Node*)malloc(sizeof(Node));
    if (!newNode) {
        printf("Memory allocation failed\n");
        return;
    }
    newNode->data = key;
    newNode->next = table[index];
    table[index] = newNode;
    printf("Separate Chaining: Inserted %d at index %d\n", key, index);
}

void freeSeparateChainingTable(Node* table[], int tableSize) {
    for (int i = 0; i < tableSize; i++) {
        Node* current = table[i];
        while (current) {
            Node* temp = current;
            current = current->next;
            free(temp);
        }
    }
}

int main() {
    int tableSize = 50, numEntries = 40;
    Node** separateChainingTable =(Node**)malloc(tableSize * sizeof(Node));
    for (int i = 0; i < tableSize; i++) {
        separateChainingTable[i] = NULL;
    }

    srand(time(0));
    int numbers[numEntries];

    for (int i = 0; i < numEntries; i++) {
        numbers[i] = rand() % 1000;
    }

    printf("\n--- Separate Chaining Insertion ---\n");
    for (int i = 0; i < numEntries; i++) {
        separateChainingInsert(separateChainingTable, numbers[i]);
    }

    freeSeparateChainingTable(separateChainingTable, tableSize);
    free(separateChainingTable);

    return 0;
}