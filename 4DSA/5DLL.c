#include<stdio.h>
#include<stdlib.h>

struct Node{
    int Data;
    struct Node* next;
    struct Node* back;
};

struct Node* arrtodll(int* arr,int n){
    if(n==0) return NULL;
    struct Node* head=(struct Node*)malloc(sizeof(struct Node));
    head->Data=arr[0];
    head->next=NULL;
    head->back=NULL;

    struct Node* mover=head;
    for(int i=1;i<n;i++){
        struct Node* temp=(struct Node*)malloc(sizeof(struct Node));
        temp->Data=arr[i];
        temp->next=NULL;
        mover->next=temp;
        temp->back=mover;
        mover=mover->next;
    }
    return head;
}

struct Node* insert(struct Node* head,int k,int val){
    if(head==NULL && k==1){
        struct Node* node=(struct Node*)malloc(sizeof(struct Node));
        node->Data=val;
        return node;
    }
    struct Node* temp=head;
    struct Node* prev=NULL;
    prev->next=temp;
    struct Node* New=(struct Node*)malloc(sizeof(struct Node));
    New->Data=val;
    int cnt=1;
    while(temp){
        if(cnt==k){
            New->next=temp;
            New->back=prev;
            prev->next=New;
            temp->back=New;
            if(k==1){
                return New;
            }
            else{
                break;
            }
        }
        else{
            prev=temp;
            temp=temp->next;
            cnt++;
        }
    }
    return head;
}

int main(){
    int n;
    printf("enter size of dll: ");
    scanf("%d",&n);
    int* arr=(int*)malloc(n *(sizeof(int)));

    printf("enter the elements of dll: ");
    for(int i=0;i<n;i++){
        scanf("%d ",&arr[i]);
    }

    struct Node* head=arrtodll(arr,n);
    struct Node* temp=head;

    while(temp){
        printf("%d ",temp->Data);
        temp=temp->next;
    }
    // temp=head;

    int k,val;
    printf("\n");
    printf("enter the kth node no. : ");
    scanf("%d\n",&k);
    printf("enter the new node value: ");
    scanf("%d\n",&val);

    head=insert(head,k,val);
    temp=head;
    while(temp){
        printf("%d ",temp->Data);
        temp=temp->next;
    }
    temp=head;

    free(arr);
    return 0;

}