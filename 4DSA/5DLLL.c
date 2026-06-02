#include <stdio.h>
#include <stdlib.h>

struct Node {
    int data;
    struct Node* prev;
    struct Node* next;
};

struct Node* createNode(int data) {
    struct Node* newNode = (struct Node*)malloc(sizeof(struct Node));
    newNode->data = data;
    newNode->prev = NULL;
    newNode->next = NULL;
    return newNode;
}
struct Node* arrtodll(int* arr,int n){
    if(n==0) return NULL;
    struct Node* head=createNode(arr[0]);

    struct Node* mover=head;
    for(int i=1;i<n;i++){
        struct Node* temp=createNode(arr[i]);
        mover->next=temp;
        temp->prev=mover;
        mover=mover->next;
    }
    return head;
}

void insertAtK(struct Node** head, int data, int k) {
    struct Node* newNode = createNode(data);
    if (k <= 0) {
        printf("Invalid position!\n");
        return;
    }
    if (*head == NULL) {
        *head = newNode;
        return;
    }
    struct Node* temp = *head;
    for (int i = 1; temp != NULL && i < k - 1; i++) {
        temp = temp->next;
    }
    if (temp == NULL) {
        printf("Position out of range!\n");
        return;
    }
    newNode->next = temp->next;
    newNode->prev = temp;
    if (temp->next != NULL) {
        temp->next->prev = newNode;
    }
    temp->next = newNode;
}

void deleteAtK(struct Node** head, int k) {
    if (*head == NULL || k <= 0) {
        printf("Invalid position or empty list!\n");
        return;
    }
    struct Node* temp = *head;
    for (int i = 1; temp != NULL && i < k; i++) {
        temp = temp->next;
    }
    if (temp == NULL) {
        printf("Position out of range!\n");
        return;
    }
    if (temp->prev != NULL) {
        temp->prev->next = temp->next;
    } else {
        *head = temp->next;
    }
    if (temp->next != NULL) {
        temp->next->prev = temp->prev;
    }
    free(temp);
}

void traverseDLL(struct Node* head, int direction) {
    if (head == NULL) {
        printf("List is empty!\n");
        return;
    }
    struct Node* temp = head;
    if (direction == 1) { 
        while (temp != NULL) {
            printf("%d ", temp->data);
            temp = temp->next;
        }
    } else if (direction == -1) { 
        while (temp->next != NULL) {
            temp = temp->next;
        }
        while (temp != NULL) {
            printf("%d ", temp->data);
            temp = temp->prev;
        }
    } else {
        printf("Invalid direction! Use 1 for forward, -1 for backward.\n");
        return;
    }
    printf("\n");
}

void displayDLL(struct Node* head) {
    struct Node* temp = head;
    printf("Doubly Linked List: ");
    while (temp != NULL) {
        printf("%d ", temp->data);
        temp = temp->next;
    }
    printf("\n");
}

int main() {
    int n;
    printf("enter size of dll: ");
    scanf("%d",&n);
    int* arr=(int*)malloc(n *(sizeof(int)));

    printf("enter the elements of dll: ");
    for(int i=0;i<n;i++){
        scanf("%d",&arr[i]);
    }
    struct Node* head=arrtodll(arr,n);
    int choice, data, k, direction;
    while (1) {
        printf("\n1. Insert at k\n2. Delete at k\n3. Traverse\n4. Display\n5. Exit\nEnter your choice: ");
        scanf("%d", &choice);
        switch (choice) {
            case 1:
                printf("Enter data and position k: ");
                scanf("%d %d", &data, &k);
                insertAtK(&head, data, k);
                break;
            case 2:
                printf("Enter position k to delete: ");
                scanf("%d", &k);
                deleteAtK(&head, k);
                break;
            case 3:
                printf("Enter direction (1 for forward, -1 for backward): ");
                scanf("%d", &direction);
                traverseDLL(head, direction);
                break;
            case 4:
                displayDLL(head);
                break;
            case 5:
                exit(0);
            default:
                printf("Invalid choice!\n");
        }
    }
    return 0;
}
