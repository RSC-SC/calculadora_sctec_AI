def somar(a, b):
    return a + b


def subtrair(a, b):
    return a - b


def multiplicar(a, b):
    return a * b


def dividir(a, b):
    if b == 0:
        raise ValueError("Não é possível dividir por zero")
    return a / b


def potencia(base, expoente):
    return base ** expoente


def fatorial(n):
    if n < 0:
        raise ValueError("Não é possível calcular fatorial de número negativo")
    if n == 0:
        return 1
    return n * fatorial(n - 1)


def raiz_quadrada(x):
    if x < 0:
        raise ValueError("Não é possível calcular raiz quadrada de número negativo")
    return x ** 0.5


def media(numeros):
    if not numeros:
        raise ValueError("Não é possível calcular média de lista vazia")
    return sum(numeros) / len(numeros)
