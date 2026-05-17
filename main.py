import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import numpy as np
import sympy as sp
import math as mt
import scipy
#-------------------------------------------------------------------------------------------------------------------------------------

Na=6.02   #Авогардр
NaM = -23
k= 1.36   #больцман
m0c = 1.995 #масса углерода
m0cm = -23 #степень массы углерода
R = 8.3 #универсальная газовая постоянная
g = 9.8  #Ускорение свободного падения
#напиши функцию внепользовательского деления для себя сделал
#сделай графики под терму
#-------------------------------------------------------------------------------------------------------------------------------------
def sum():
    a = 0
    N = int(input('Сколько чисел вы хотите сложить: '))
    if N > 255:
        print('мы это не потянем')
    elif 0<N<=255:
        for i in range(N):
            sym = int(input('введите число: '))
            a += sym
        print('ответ: ', a)
def min():
    a = int(input('Из какого числа вы хотите вычесть: '))
    N = int(input('Сколько чисел вы хотите вычесть: '))
    if N > 255:
        print('мы это не потянем')
    elif 0<N<=255:
        for i in range(N):
            sym = int(input('введите число: '))
            a -= sym
        print('ответ: ', a)
def mult():
    a = int(input('Какое число вы хотите умножить: '))
    N = int(input('Сколько множителей: '))
    if N > 100:
        print('мы это не потянем')
    elif 0<N<=100:
        for i in range(N):
            sym = int(input('введите число: '))
            a=a*sym
        print('ответ: ', a)   
def divide():
    a = int(input('Какое число вы хотите разделить: '))
    N = int(input('Сколько делителей: '))
    if N > 100:
        print('мы это не потянем')
    elif 0<N<=100:
        for i in range(N):
            sym = int(input('введите число: '))
            a=a/sym
        print('ответ: ', a)
def devdiv(n,m):
    return n/m
def devmult(n,m):
    return n*m
def singraph(n):
    A = []
    X = []
    for x in np.arange(-n,n+1,0.1):
        a = mt.sin(x)
        X.append(x)
        A.append(a)
        
    plt.plot(X,A)
    plt.title('X от А')
    plt.show()
def isobar():
    ch = int(input('Введите выбор графика'))
    T =[]                                                           #ДОДЕЛАЙЙ ДОДИК
    V = []
    for x in np.arange(1,7):
        T.append(x)
        V.append(x)
    p = [x for x in range(1,7)]
    plt.grid(True)
    if ch == 1: 
        plt.plot(V,T)
    if ch == 2: 
        plt.plot(p,T)
    if ch == 3: 
        plt.plot(V,p)
    plt.title('Изобарный процесс')
    plt.show()
def isohor():
    ch = int(input('Введите выбор графика'))
    T =[]                                                           
    p = []
    for x in np.arange(1,7):
        T.append(x)
        p.append(x)
    V = [x for x in range(1,7)]
    plt.grid(True)
    if ch == 1: 
        plt.plot(V,T)
    if ch == 2: 
        plt.plot(p,T)
    if ch == 3: 
        plt.plot(V,p)
    plt.title('Изохорный процесс')
    plt.xlabel('V, обьем')
    plt.ylabel('T, температура')
    plt.show()
def isoterm():
    ch = int(input('Введите выбор графика'))
    V = []
    T =[]                                                           #ДОДЕЛАЙЙ ДОДИК p = const/v
    p = []
    
    for x in np.arange(0.1,3,0.1):
        V.append(x)
        T.append(1)
        e = (1/x)
        p.append(e)
    plt.xlim(0,3)
    plt.grid(True)
    if ch == 1: 
        plt.plot(V,T)
        plt.ylabel('V, обьем')
        plt.xlabel('T, температура')
    if ch == 2: 
        plt.plot(p,T)
        plt.xlabel('p, давление')
        plt.ylabel('T, температура')
    if ch == 3: 
        plt.plot(p,V)
        plt.xlabel('p, давление')
        plt.ylabel('V, обьем')

    plt.title('Изохорный процесс')
    plt.show()
def gyperbola(n):
    A = [float(x)for x in np.arange(-n,0,0.01)]
    A1 = [float(x)for x in np.arange(0,n+1,0.01)]
    A.extend(A1)
    X = [float(1/x)for x in np.arange(-n,0,0.01)]
    X1 = [float(1/x)for x in np.arange(0,n+1,0.01)]
    X.extend(X1)
    plt.plot(A,X)
    plt.grid(True)
    plt.xlim(-n,n)
    plt.ylim(-n,n)
    plt.title('X от А')
    plt.show()
def hand():
    data = input().split()
    stack = []						
    for x in data:					
        if x in "+-*/":	
            op2 =float(stack.pop())		
            op1 =float(stack.pop())	
            if   x == "+": res = op1 + op2	
            elif x == "-": res = op1 - op2	
            elif x == "*": res = op1 * op2	
            elif x == "/": res = op1 / op2

            stack.append ( res )			
        else:
            stack.append ( x )			
    print ( stack[0] )	    
#-----------------------------------------------------------------------------------------------------------------------------
def kinema0():
    while True:
        print('Раздел')
        print('1.Основные формулы')
        print('2.Движение тела в системе координат')
        print('3.Движение тела брошенного горизонтально')
        men =int(input('Что вы выберете?'))
        if men == 1:
            kinema()
        elif men == 2:
            kinemaxy()
        elif men == 3:
            kinemag()
        elif men == 0:
            break
        else:
            print('Повторите запрос')
def kinemaxy():
    while True:
        print('1.Уравнение движения по оси х[x]')
        print('2.Уравнение движения по оси y[y]')
        print('3.Уравнение проекций скорости по оси х[vx]]')
        print('4.Уравнение проекций скорости по оси у[vy]')
        print('5.Скорость тела в любой момент времени[V]')
        print('0.Вернуться назад')
        men = int(input('Что вы выберете?'))
        if men == 1:
            x0= float(input('Введите начальное положение тела[x0]'))
            v= float(input('Введите скорость тела по оси х[vx]'))
            t= float(input('Введите время движения[t]'))
            x = x0+v*t
            print('x= ', x)
        elif men == 2:
            x0= float(input('Введите начальное положение тела[y0]'))
            v= float(input('Введите скорость тела по оси y[vy]'))
            t= float(input('Введите время движения[t]'))
            x = x0+v*t
            print('y= ', x)
        elif men == 3:
            a= float(input('Введите угол по которому движется тело относительно начала координат[a]'))
            t= float(input('Введите скорость тела [v]'))
            vx = v*mt.cos(a)
            print('Vx= ', vx)
        elif men == 4:
            a= float(input('Введите угол по которому движется тело относительно начала координат в радианах[a]'))
            t= float(input('Введите скорость тела [v]'))
            vx = v*mt.sin(a)
            print('Vy= ', vx)
        elif men == 5:
            vx= float(input('Введите проекцию скоростипо оси x [vx]'))
            vy= float(input('Введите проекцию скоростипо оси y [vy]'))
            v = mt.sqrt(vx**2+vy**2)
            print('V= ', v)
        
        elif men == 0:
            break
        else:
            print('Повторите запрос')
def kinemag():
    while True:
        print('1.Движение по оси х[x]')
        print('2.Высота на которую поднято тело[у]')
        print('3.Время падения [t]')
        print('4.Дальность полета[s]')
        print('5.Скорость тела в любой момент времени[V]')
        print('0.Вернуться назад')
        men = int(input('Что вы выберете?'))
        if men == 1:
            x0= float(input('Введите скорость тела по оси х[v0]'))
            t= float(input('Введите время полета[t]'))
            x = x0*t
            print('x= ', x)
        elif men == 2:
            t= float(input('Введите время падения[t]'))
            X = (g*t**2)/2
            print('h= ',X)
        elif men == 3:
            h= float(input('Введите высоту на которой находится тело[h]'))
            t = mt.sqrt(2*h/g)
            print('t= ', t)
        elif men == 4:
            d = int(input('Известно ли вам время полета? 1.Да 2.Нет '))
            if d == 1:
                x0= float(input('Введите начальную скорость тела[v0]'))
                t= float(input('Введите время полета[t]'))
                x = x0*t
                print('S= ', s)
            elif d == 2:
                s = x0*mt.sqrt(2*h/g)
                print('S= ', s)
        elif men == 5:
            vx= float(input('Введите проекцию скоростипо оси x [vx]'))
            vy= float(input('Введите проекцию скоростипо оси y [vy]'))
            v = mt.sqrt(vx**2+vy**2)
            print('V= ', v)
        elif men == 0:
            break
        else:
            print('Повторите запрос')
def temp():
    while True:
        print('1.Температура через среднюю кинетическую энергию поступательного движения молекул газа [T]')
        print('2.Средняя кинетическая энергия поступательного движения через температуру[T]')
        print('3.Давление через Температуру и концентрацию [T,n]')
        print('4.Средняя квадратичная скорость газа[V]')
        print('0.Вернуться назад')
        men = int(input('Что вы выберете?'))
        if men == 1:
            E= float(input('Введите среднюю кинетическую энергию поступательного движения молекул газа[Еср]'))
            T = (2*E)/(3*k)
            print('T= ', T)
        elif men == 2:
            T= float(input('Введите Температуру газа[T]'))
            E = 3*k*T/2
            print('Ecр= ', E)
        elif men == 3:
            T= float(input('Введите Температуру газа[T]'))
            n= float(input('Введите концетрацию газа[n]'))
            P = k*n*T
            print('T= ', T)
        elif men == 4:
            m0 = float(input('Введите массу молекул газа[m0]'))
            T = float(input('Введите температуру газа[T]'))
            V = mt.sqrt(3*k*T/m0)
            print('P= ', P)
        elif men == 0:
            break
        else:
            print('Повторите запрос')
def perfctgas():
    while True:
        print('1.Концентрация [n]')
        print('2.Связь микро и макропараметров[p]')
        print('3.Давление через кинетическую энергию газа[p]')
        print('4.Давление через плотность газа[p]')
        print('0.Вернуться назад')
        men = int(input('Что вы выберете?'))
        if men == 1:
            N = float(input('Введите число частиц газа[N]'))
            V = float(input('Введите обьем газа[V]'))
            n = N/V
            print('n= ', n)
        elif men == 2:
            m0 = float(input('Введите массу молекул газа[m0]'))
            V = float(input('Введите среднюю скорость молекулы газа[V]'))
            n = float(input('Введите концентрацию газа[n]'))
            P = n*m0*(V**2)/3
            print('P= ', P)
        elif men == 3:
            print('1. Выразить через формулу кинетической энергии[(m0V**2)/2] ')
            print('2. Выразить через среднюю кинетическую энергию[E] ')
            d = int (input('Что выберете?'))
            if d == 1:
                m0 = float(input('Введите массу молекул газа[m0]'))
                V = float(input('Введите среднюю скорость молекулы газа[V]'))
                n = float(input('Введите концентрацию газа[n]'))
                P = 2*n*m0*(V**2)/6                                          #2/3nm0v2/2
                print('P= ', P)
            if d == 2:
                
                E = float(input('Введите среднюю кинетическую энергию газа[Е]'))
                n = float(input('Введите концентрацию газа[n]'))
                P = 2*n*E/3                                          #2/3nm0v2/2
                print('P= ', P)
        elif men == 4:
            p = float(input('Введите массу молекул газа[ρ]'))
            V = float(input('Введите среднюю скорость молекулы газа[V]'))
            P = p*(V**2)/3
            print('P= ', P)
        elif men == 0:
            break
        else:
            print('Повторите запрос')
def formmct():
    while True:
        print('')
        print('1.Относительная атомная масса [Ar]')
        print('2.Относительная молекулярная масса[Mr]')
        print('3.Количество вещества')
        print('4.Молярная масса')
        print('5.Масса молекулы')
        print('0.Вернуться')
        men = int(input('Что вы выберете?'))
        print('')
        if men == 1:
            m0 = float(input('Введите числовое значение массы атома элемента'))
            m0m = float(input('Введите показатель степени массы атома элемента'))
            Arc = m0/m0c
            Arm = m0m/m0cm
            print('Ar= ',Arc, '*10^',Arm, sep ='')
            
        elif men == 2:
            m0 = float(input('Введите числовое значение массы молекулы элемента'))
            m0m = float(input('Введите показатель степени массы молекулы элемента'))
            Arc = m0/m0c
            Arm = m0m/m0cm
            print('Mr= ',Arc, '*10^',Arm, sep ='')
        elif men == 3:
            print('Есть две формулы, одна: N/Na(Na = const), вторая: m/M')
            d = int(input('какую выберете? '))
            if d == 1:
                N = float(input('Введите количество частиц вещества'))
                print('v = ',devdiv(N,Na))
            elif d == 2:
                M = float(input('Введите молярную массу вещества [M]'))
                m = float(input('Введите массу вещества [m]'))
                print('v = ',devdiv(m,M))
        elif men == 4:
            v = float(input('Введите количество вещества [v]'))
            m = float(input('Введите массу вещества [m]'))
            print('v = ',devdiv(m,v))
        elif men == 0:
            break 
        else:
            print('Повторите запрос')
def gaslaw():
    while True:
        print('1.Изобары')
        print('2.Изохоры')
        print('3.Изотермы')
        men = int(input('Что вы выберете?'))
        if men == 1:
            isobar()
        elif men == 2:
            isohor()
        elif men == 3:
            isoterm()
        elif men == 0:
            break
        else:
            print('Повторите запрос')
def formthrm():
    while True:
        print('1.Количество теплоты')
        print('2.Работа газа и над газом')
        print('0.Вернуться')
        d = int(input('Количество теплоты '))
        if d == 1:
            while True:
                print('1.Количество теплоты при плавлении(+)/кристаллизации(-)')
                print('2.Количество теплоты при парообразовании(+)/конденсации(-)')
                print('3.Количество теплоты при нагревании(+)/охлаждении(-)')
                print('4.Количество теплоты при сгорании(+)')
                men = int(input('Что выберете?  '))
                if men == 1:
                    lam = float(input('Введите удельную теплоту плавления[λ]'))
                    m = float(input('Введите массу вещества[m]'))
                    print('Q=', devmult(lam,m))
                elif men == 2:
                    l = float(input('Введите удельную теплоту парообразования[L]'))
                    m = float(input('Введите массу вещества[m]'))
                    print('Q=', devmult(l,m))
                elif men == 3:
                    c = float(input('Введите удельную теплоемкость[с]'))
                    m = float(input('Введите массу вещества[m]'))
                    t = float(input('Введите время нагрева[t]'))
                    Q = c*m*t
                    print('Q=', Q)
                elif men == 4:
                    q = float(input('Введите удельную теплоту сгорания[q]'))
                    m = float(input('Введите массу вещества[m]'))
                    print('Q=', devmult(q,m))
                elif men == 0:
                    break
        elif d == 2:
            while True:
                print('1.Внутренняя энергия одноатомного идеального газа[U]')
                print('2.Работа газа при изобарном процессе[A]')
                print('3.Работа при изотермическом процессе[A]')
                print('4.Работа при изохорном процессе[A]')
                men = int(input('Что выберете? '))
                if men==1:
                    t = float(input('Введите температуру[Т]'))
                    v = float(input('Введите количество вещества[v]'))
                    U = 3*v*R*t/2
                    print('U=', U)
                elif men==2:
                    p = float(input('Введите давление[p]'))
                    v = float(input('Введите обьем[V]'))
                    print('A=', devmult(p,v))
                elif men==3:
                    p = float(input('Введите давление[p]'))                         #сделать
                    v = float(input('Введите обьем[V]'))
                    print('A=', devmult(p,v))
                elif men==4:
                    print('A= 0')
                elif men == 0:
                    break
        elif d == 0:
            break            
def kinema():
    while True:
        print('1.Уравнение равномерного движения[x]')
        print('2.Уравнение равнопеременного движения[x]')
        print('3.Перемещине равномерного движения [s]')
        print('4.Перемещине равнопеременного движения [s]')
        print('5.Ускорение равнопеременного движения[a]')
        print('0.Вернуться назад')
        men = int(input('Что вы выберете?'))
        if men == 1:
            x0= float(input('Введите начальное положение тела[x0]'))
            v= float(input('Введите скорость тела[v]'))
            t= float(input('Введите время движения[t]'))
            x = x0+v*t
            print('x= ', x)
        elif men == 2:
            x0= float(input('Введите начальное положение тела[x0]'))
            v0= float(input('Введите начальную скорость тела[v0]'))
            t= float(input('Введите время движения[t]'))
            a= float(input('Введите ускорение движения[a]'))
            X = x0+v0*t+(a*t**2)/2
            print('x= ',X)
        elif men == 3:
            s=x-x0
            print('S= ', s)
        elif men == 4:
            s =v0*t+(a*t**2)/2
            print('S= ', s)
        elif men == 5:
            a =(v-v0)/2
            print('a= ', a)
        
        elif men == 0:
            break
        else:
            print('Повторите запрос')
#---------------------------------------------------------------------------------------------------------------------------------------
def mctt():
    while True:
        print('Молекулярная физика или Термодинамика?')
        print('1.Молекулярная Физика')
        print('2.Термодинамика')
        men = int(input('Что вы выберете?'))
        if men == 1:
            mct()
        elif men == 2:
            thermo() 
        elif men == 0:
            break
def meck():
    while True:
        print('Разделы механики')
        print('1.Кинематика')
        print('2.Динамика')
        print('3.Статика')
        men =int(input('Что вы выберете?'))
        if men == 1:
            kinema0()
        elif men == 2:
            dynamic()
        elif men == 3:
            static()
        elif men == 0:
            break
        else:
            print('Повторите запрос')
def mct():
    while True:
        print('1.Основвные формулы')
        print('2.Идеальный газ')
        print('3.Температура')
        men = int(input('Что вы выберете?'))
        if men == 1:
            formmct()
        elif men == 2:
            perfctgas()
        elif men == 3:
            temp()
        elif men == 0:
            break
        else:
            print('Повторите запрос')
def optic():
    print('В разработке')
    # while True:
    #         print('1.Преломление света')
    #         print('2.Линза')
    #         print('3.Дифракционая сетка')
    #         men = int(input('Что вы выберете?'))
    #         if men == 1:
    #             formmc()
    #         elif men == 2:
    #             perfctga()
    #         elif men == 3:
    #             tep()
    #         elif men == 4:
    #             eqprfcgs()
    #         elif men == 0:
    #             break
    #         else:
    #             print('Повторите запрос')
def thermo():
    while True:
        print('1.Основвные формулы')
        print('2.Газовые законы')
        men = int(input('Что вы выберете?'))
        if men == 1:
            formthrm()
        elif men == 2:
            gaslaw()
        elif men == 0:
            break
        else:
            print('Повторите запрос')
def phys0():
    while True:
        print('Разделы физики:')
        print('1.Механика')
        print('2.Молекулярная физика и термодинамика') 
        print('3.Оптика')
        print('4.Электричество')
        men = int(input('Что вы выберете?'))
        if men == 1:
            meck()
        elif men == 2:
            mctt()
        elif men == 3:
            optic()
        elif men == 4:
            thermo()
def math0():
    print('1.Алгебра')
    print('2.Геометрия')
    print('3.Вероятность')
def menu(n):

    while True:
        if n == 1:
            phys0()
        elif n == 2:
            math0()
        elif n == 3:
            hand()
        else:
            print('такого значения не существет')

#-------------------------------------------------------------------------------------------------9,
isoterm()
print('Приветствую, чем могу помочь?')
print('1.Физика')
print('2.Математика')
print('3.Ручной Ввод')
znach = int(input('Что вы хотите выбрать?  '))
menu(znach)
