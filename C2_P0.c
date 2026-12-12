#include <stdio.h>
int sum_digits(int n) {
    int s = 0;
    while (n > 0) {
        s += n % 10;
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
