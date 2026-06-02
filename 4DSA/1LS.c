#include <stdio.h>

void linearSearch(int arr[], int n, int target) {
    int comparisons = 0;
    for (int i = 0; i < n; i++) {
        comparisons++; 
        printf("Comparison %d: Checking arr[%d] = %d\n", comparisons, i, arr[i]);

        if (arr[i] == target) {
            printf("Found %d at index %d after %d comparisons.\n", target, i, comparisons);
            return;
        }
    }
    printf("%d not found in the array after %d comparisons.\n", target, comparisons);
}

int main() {
    int n, target;
    printf("Enter the number of elements in the array: ");
    scanf("%d", &n);
    
    int arr[n];
    printf("Enter the elements of the array:\n");
    for (int i = 0; i < n; i++) {
        scanf("%d", &arr[i]);
    }

    printf("Enter the element to search: ");
    scanf("%d", &target);

    linearSearch(arr, n, target);

    return 0;
}
