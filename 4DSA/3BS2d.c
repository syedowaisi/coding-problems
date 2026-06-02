#include <stdio.h>
#include<stdlib.h>
// complete sorting 2d array rowwise..
void selection_sort_2d(int **arr, int rows, int cols) {
    int i,j,minindex;
    for(i=0;i<rows;i++){
        for(j=0;j<cols-1;j++){
            minindex=j;
            for(int k=j+1;k<cols;k++){
                if(arr[i][k]<arr[i][j]){//minindex/[j]
                    minindex=k;
                }
            }
            if(minindex!=j){
                int temp = arr[i][j];
                arr[i][j] = arr[i][minindex];
                arr[i][minindex] = temp;
            }
        }
    }
}
void bubble_sort(int **arr,int rows,int cols){
    for(int i=0;i<rows;i++){
        for(int j=cols-1;j>0;j--){
            for(int k=0;k<j;k++){
                if(arr[i][k]>arr[i][k+1]){
                    int temp=arr[i][k+1];
                    arr[i][k+1]=arr[i][k];
                    arr[i][k]=temp;
                }
            }
        }
    }
}

void print_array(int **arr, int rows, int cols) {
    printf("sorted arr is:\n");
    for (int i = 0; i < rows; i++) {
        for (int j = 0; j < cols; j++) {
            printf("%d ", arr[i][j]);
        }
        printf("\n");
    }
}

int bs(int *arr,int cols,int target,int count){
    int low=0,high=cols-1;
    while(low<=high){
        int mid=low + (high-low)/2;
        printf("mid element is:%d\n",arr[mid]);
        if(arr[mid]==target){
            printf("found at index %d in row %d:",mid,count);
            return 1;
        }
        else if(arr[mid]<target){
            low=mid+1;
        }
        else{
            high=mid-1;
        }
    }
    printf("Target not found in %d row.\n",count);
    return 0;
}
int main() {
    int n,m;
    printf("enter the no. of rows: ");
    scanf("%d",&n);
    printf("enter the no. of cols: ");
    scanf("%d",&m);

    printf("Enter elements for a nxm 2D array:\n");
    int **arr = (int **)malloc(n * sizeof(int *));
    for (int i = 0; i < n; i++) {
        arr[i] = (int *)malloc(m * sizeof(int));
    }

    int i,j;
    for (i = 0; i < n; i++) {
        for (j = 0; j < m; j++) {
            scanf("%d", &arr[i][j]);
        }
    }
    printf("\n");

    int target;
    printf("enter target: ");
    scanf("%d",&target);
    printf("\n");

// call for sorting
    bubble_sort(arr,n,m);
    print_array(arr,n,m);
    
    // call for bs
    int count=0;
    for(int i=0;i<n;i++){
        count++;
        if(arr[i][0]<=target && target<=arr[i][m-1]){
            if(bs(arr[i],m,target,count)){
                break;
            }
        }
    }
    for (int i = 0; i < n; i++) {
        free(arr[i]);
    }
    free(arr);

    return 0;
}
