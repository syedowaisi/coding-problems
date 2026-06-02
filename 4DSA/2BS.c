#include <stdio.h>

void binarySearch(int arr[], int n, int target) {
    int low = 0, high = n - 1;
    int comparisons = 0;
//selection sorting
    for (int i = 0; i < n - 1; i++) {
        for (int j = i + 1; j < n; j++) {
            if (arr[i] > arr[j]) {
                int temp = arr[i];
                arr[i] = arr[j];
                arr[j] = temp;
            }
        }
    }

    printf("Array after sorting: ");
    for (int i = 0; i < n; i++) {
        printf("%d ", arr[i]);
    }
    printf("\n");

    while (low <= high) {
        comparisons++; 
        int mid = low + (high - low) / 2;
        
        printf("Comparison %d: Checking mid index %d, value %d\n", comparisons, mid, arr[mid]);

        if (arr[mid] == target) {
            printf("Found %d at index %d after %d comparisons.\n", target, mid, comparisons);
            return;
        } else if (arr[mid] < target) {
            low = mid + 1;
        } else {
            high = mid - 1;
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

    binarySearch(arr, n, target);

    return 0;
}
