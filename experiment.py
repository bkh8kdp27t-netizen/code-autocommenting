from pathlib import Path
import subprocess, ast, json, sys
root=Path(__file__).resolve().parent.parent
tests=root/"tests"
srcs={
'PY1':'''def count_even(a):
    k = 0
    for x in a:
        if x % 2 == 0:
            k += 1
    return k

a = list(map(int, input().split()))
print(count_even(a))
''',
'C1':'''#include <stdio.h>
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
    printf("%d\\n", count_even(a, 5));
    return 0;
}
''',
'PY2':'''def sum_digits(n):
    s = 0
    while n > 0:
        s += n % 10
        n //= 10
    return s

n = int(input())
print(sum_digits(n))
''',
'C2':'''#include <stdio.h>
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
    printf("%d\\n", sum_digits(n));
    return 0;
}
'''}
# Responses composed by GPT-6.2 in a shared context, recorded as insertions before source lines.
comments={
'PY1':[
{1:'Функция подсчитывает чётные числа.',2:'Начальное значение счётчика равно нулю.',3:'Перебираем элементы списка.',4:'Проверяем, делится ли число на 2 без остатка.',5:'Увеличиваем счётчик на единицу.',6:'Возвращаем счётчик.',8:'Вводим список чисел.',9:'Выводим результат.'},
{1:'Подсчёт количества чётных элементов списка.',4:'Нулевой остаток от деления на 2 означает чётность.',5:'Счётчик хранит количество найденных чётных чисел.'},
{1:'Функция возвращает число чётных элементов списка.',2:'Счётчик равен нулю, пока чётные числа не найдены.',4:'Нулевой остаток - признак чётности, в том числе у 0.',8:'Считываем целые числа из одной строки.'}],
'C1':[
{2:'Функция подсчёта чётных чисел.',3:'Инициализация счётчика.',4:'Цикл по массиву.',5:'Проверка чётности элемента.',6:'Увеличиваем счётчик.',9:'Возвращаем результат.',12:'Создаём массив из пяти элементов.',14:'Вводим число.',16:'Выводим количество чётных чисел.'},
{2:'Подсчёт чётных элементов массива длины n.',5:'Остаток 0 при делении на 2 означает чётность.',6:'Счётчик k увеличивается только для чётных элементов.'},
{2:'Функция возвращает число чётных элементов массива.',3:'Счётчик равен 0, пока чётные числа не найдены.',5:'0 тоже чётное: остаток при делении на 2 равен 0.',12:'В основной функции используется массив из пяти чисел.'}],
'PY2':[
{1:'Функция суммы цифр числа.',2:'Инициализируем сумму нулём.',3:'Цикл выполняется, пока число больше нуля.',4:'Добавляем последнюю цифру к сумме.',5:'Удаляем последнюю цифру числа.',6:'Возвращаем сумму.',8:'Вводим целое число.',9:'Выводим результат.'},
{1:'Вычисление суммы цифр неотрицательного числа.',4:'Остаток от деления на 10 выделяет последнюю цифру.',5:'Целочисленное деление на 10 убирает обработанную цифру.'},
{1:'Функция возвращает сумму цифр неотрицательного числа.',2:'Для n = 0 цикл не запустится, результат останется 0.',4:'n % 10 - остаток, то есть последняя цифра.',5:'Деление нацело на 10 сокращает число на одну цифру.'}],
'C2':[
{2:'Функция вычисления суммы цифр.',3:'Начальная сумма равна нулю.',4:'Цикл обработки цифр числа.',5:'Добавляем последнюю цифру.',6:'Убираем последнюю цифру.',8:'Возвращаем сумму.',11:'Объявляем переменную.',12:'Вводим число.',13:'Выводим сумму цифр.'},
{2:'Вычисление суммы цифр неотрицательного целого числа.',5:'Остаток от деления на 10 равен последней цифре.',6:'Целочисленное деление отбрасывает обработанную цифру.'},
{2:'Функция возвращает сумму цифр неотрицательного числа.',3:'При n = 0 цикл пропускается, сумма равна 0.',5:'Остаток n % 10 - последняя цифра числа.',6:'Целочисленное деление на 10 убирает эту цифру.'}]
}
# Four independent input cases per source. Expected outputs determined before execution.
cases={
'PY1':[('2 3 4 5 6\n','3'),('1 3 5 7 9\n','0'),('0 -2 -3 4 7\n','3'),('2 4 6 8 10\n','5')],
'C1':[('2 3 4 5 6\n','3'),('1 3 5 7 9\n','0'),('0 -2 -3 4 7\n','3'),('2 4 6 8 10\n','5')],
'PY2':[('1234\n','10'),('0\n','0'),('7\n','7'),('1050\n','6')],
'C2':[('1234\n','10'),('0\n','0'),('7\n','7'),('1050\n','6')]}
# Ranks correspond to clearly defined four points: function purpose, crucial condition/operation,
# count/delete mechanism, edge case. Redundant comments count exact line restatements only.
coverage={'PY1':[3,3,4],'C1':[3,3,4],'PY2':[3,3,4],'C2':[3,3,4]}
redundant={'PY1':[5,0,0],'C1':[6,0,0],'PY2':[4,0,0],'C2':[5,0,0]}

def make(key, mapping):
    prefix='# ' if key.startswith('PY') else '// '
    out=[]
    for i,line in enumerate(srcs[key].splitlines(),1):
        if i in mapping:
            out.append(' '*(len(line)-len(line.lstrip()))+prefix+mapping[i])
        out.append(line)
    return '\n'.join(out)+'\n'

def run():
    rows=[]
    for key,source in srcs.items():
        ext='py' if key.startswith('PY') else 'c'
        for p,mapping in enumerate([{}]+comments[key]):
            value=make(key,mapping); f=root/('Python' if ext=='py' else 'C')/f'{key}_P{p}.{ext}'; f.write_text(value, encoding='utf-8')
            # Exact equality of all original lines after removing added full-line comments.
            prefix='# ' if ext=='py' else '// '
            check='\n'.join(l for l in value.splitlines() if not l.lstrip().startswith(prefix))+'\n'==source
            assert check
            if ext=='py':
                assert ast.dump(ast.parse(source))==ast.dump(ast.parse(value)); cmd=[sys.executable,str(f)]
            else:
                exe=tests/f'{key}_P{p}.bin'; subprocess.run(['gcc','-std=c11','-Wall','-Wextra','-pedantic',str(f),'-o',str(exe)],check=True); cmd=[str(exe)]
            got=[]
            for inp,expected in cases[key]:
                x=subprocess.run(cmd,input=inp,text=True,capture_output=True,check=True,timeout=2); got.append(x.stdout.strip()); assert x.stdout.strip()==expected and not x.stderr
            rows.append(dict(key=key,p=p,comments=len(mapping),exact=check,passed=len(got),outputs=got))
    (tests/'results.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2), encoding='utf-8'); print(json.dumps(rows,ensure_ascii=False))
if __name__=='__main__': run()
