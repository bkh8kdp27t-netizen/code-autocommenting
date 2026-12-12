#include <stdio.h>
// Функция возвращает число чётных элементов массива.
int count_even(int a[], int n) {
    // Счётчик равен 0, пока чётные числа не найдены.
    int k = 0;
    for (int i = 0; i < n; i++) {
        // 0 тоже чётное: остаток при делении на 2 равен 0.
        if (a[i] % 2 == 0) {
            k++;
        }
    }
    return k;
}
int main(void) {
    // В основной функции используется массив из пяти чисел.
    int a[5];
    for (int i = 0; i < 5; i++) {
        scanf("%d", &a[i]);
    }
    printf("%d\n", count_even(a, 5));
    return 0;
}
