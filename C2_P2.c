#include <stdio.h>
// Вычисление суммы цифр неотрицательного целого числа.
int sum_digits(int n) {
    int s = 0;
    while (n > 0) {
        // Остаток от деления на 10 равен последней цифре.
        s += n % 10;
        // Целочисленное деление отбрасывает обработанную цифру.
        n /= 10;
    }
    return s;
}
int main(void) {
    int n;
    scanf("%d", &n);
    printf("%d\n", sum_digits(n));
    return 0;
}
