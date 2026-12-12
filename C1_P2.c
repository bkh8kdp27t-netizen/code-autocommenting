#include <stdio.h>
// Подсчёт чётных элементов массива длины n.
int count_even(int a[], int n) {
    int k = 0;
    for (int i = 0; i < n; i++) {
        // Остаток 0 при делении на 2 означает чётность.
        if (a[i] % 2 == 0) {
            // Счётчик k увеличивается только для чётных элементов.
            k++;
        }
    }
    return k;
}
int main(void) {
    int a[5];
    for (int i = 0; i < 5; i++) {
        scanf("%d", &a[i]);
    }
    printf("%d\n", count_even(a, 5));
    return 0;
}
