#include <stdio.h>
// Функция возвращает сумму цифр неотрицательного числа.
int sum_digits(int n) {
    // При n = 0 цикл пропускается, сумма равна 0.
    int s = 0;
    while (n > 0) {
        // Остаток n % 10 - последняя цифра числа.
        s += n % 10;
        // Целочисленное деление на 10 убирает эту цифру.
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
