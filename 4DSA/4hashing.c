#include <stdio.h>
#include <stdlib.h>

#define SIZE 50

typedef struct HashTable {
    int *table;
} HashTable;

int hash1(int k) {
    return k % 47;
}

int hash2(int k) {
    return 7 - (k % 7);
}
int search(HashTable *ht, int n) {
    int index = hash1(n);
    if (ht->table[index] == n) {
        return index;
    }
    return index;
}
int delete(HashTable *ht, int n) {
    int index = hash1(n);
    if (ht->table[index] == n) {
        ht->table[index] = -1;
        return 1; 
    }
    return 0; 
}
void initHashTable(HashTable *ht) {
    ht->table = (int *)malloc(SIZE * sizeof(int));

    for (int i = 0; i < SIZE; i++) {
        ht->table[i] = -1; 
    }
}

int insertLinear(HashTable *ht, int n) {
    int index = search(ht,n);
    int probes = 0;
    while (ht->table[index] != -1) {
        if (ht->table[index] == n) {
            if (delete(ht, n) == 1) {
                printf("Number %d was already present at index %d and was deleted successfully.\n", n, index);
            }
            break; 
        }
        index = (index + 1) % SIZE;  
        probes++;
    }
    ht->table[index] = n;
    printf("\n");
    printf("number %d is inserted at index %d  ",n,index);
    return probes;
}

int insertQuadratic(HashTable *ht, int n) {
    int index = search(ht,n);
    int probes = 0;
    int i = 1;
    while (ht->table[index] != -1) {
        if (ht->table[index] == n) {
            if (delete(ht, n) == 1) {
                printf("Number %d was already present at index %d and was deleted successfully.\n", n, index);
            }
            break; 
        }
        index = (index + i * i) % SIZE; 
        probes++;
        i++;
    }
    ht->table[index] = n;
    printf("\n");
    printf("number %d is inserted at index %d  ",n,index);
    return probes;
}

int insertDoubleHashing(HashTable *ht, int n) {
    int index = search(ht,n);
    int probes = 0;
    while (ht->table[index] != -1) {
        if (ht->table[index] == n) {
            if (delete(ht, n) == 1) {
                printf("Number %d was already present at index %d and was deleted successfully.\n", n, index);
            }
            break; 
        }
        index = (index + hash2(n)) % SIZE;  
        probes++;
    }
    ht->table[index] = n;
    printf("\n");
    printf("number %d is inserted at index %d  ",n,index);
    return probes;
}

void generateRandomNumbers(int *numbers, int count) {
    for (int i = 0; i < count; i++) {
        numbers[i] = rand() % 1000;  
    }
}

void insertRandomNumbersAndDisplay() {
    int numbers[40];
    generateRandomNumbers(numbers, 40);

    HashTable ht;
    initHashTable(&ht);

    printf("Inserting with Linear Probing:\n");
    for (int i = 0; i < 40; i++) {
        int probes = insertLinear(&ht, numbers[i]);
        printf("Number %d inserted with %d probes\n", numbers[i], probes);
    }

    initHashTable(&ht);
    printf("\nInserting with Quadratic Probing:\n");
    for (int i = 0; i < 40; i++) {
        int probes = insertQuadratic(&ht, numbers[i]);
        printf("Number %d inserted with %d probes\n", numbers[i], probes);
    }

    initHashTable(&ht);
    printf("\nInserting with Double Hashing:\n");
    for (int i = 0; i < 40; i++) {
        int probes = insertDoubleHashing(&ht, numbers[i]);
        printf("Number %d inserted with %d probes\n", numbers[i], probes);
    }
}

int main() {
    insertRandomNumbersAndDisplay();
    return 0;
}
