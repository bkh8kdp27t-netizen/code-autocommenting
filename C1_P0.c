#include <stdio.h>
int count_even(int a[], int n) {
    int k = 0;
    for (int i = 0; i < n; i++) {
        if (a[i] % 2 == 0) {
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
