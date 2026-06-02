#include <stdio.h>

void selection_sort_2d(int arr[3][3], int rows, int cols) {
    int total = rows * cols;
    int i, j, minIndex;

    for (i = 0; i < total - 1; i++) {
        minIndex = i;

        for (j = i + 1; j < total; j++) {
            int rowI = i / cols, colI = i % cols;
            int rowJ = j / cols, colJ = j % cols;

            if (arr[rowJ][colJ] < arr[rowI][colI]) {
                minIndex = j;
            }
        }

        if (minIndex != i) {
            int rowI = i / cols, colI = i % cols;
            int rowMin = minIndex / cols, colMin = minIndex % cols;

            int temp = arr[rowMin][colMin];
            arr[rowMin][colMin] = arr[rowI][colI];
            arr[rowI][colI] = temp;
        }
    }
}

void print_array(int arr[3][3], int rows, int cols) {
    for (int i = 0; i < rows; i++) {
        for (int j = 0; j < cols; j++) {
            printf("%d ", arr[i][j]);
        }
        printf("\n");
    }
}

int main() {
    int arr[3][3] = {
        {64, 25, 12},
        {22, 11, 90},
        {33, 54, 1}
    };

    int rows = 3, cols = 3;

    printf("Original 2D array:\n");
    print_array(arr, rows, cols);

    selection_sort_2d(arr, rows, cols);

    printf("Sorted array is:\n");
    print_array(arr, rows, cols);

    return 0;
}
