import sys

from src.calculadora import dividir, fatorial, media, multiplicar, potencia, raiz_quadrada, somar, subtrair


def main():
    print("Calculadora")
    print(f"2 + 3 = {somar(2, 3)}")
    print(f"5 - 1 = {subtrair(5, 1)}")
    print(f"4 * 2 = {multiplicar(4, 2)}")
    print(f"10 / 2 = {dividir(10, 2)}")
    print(f"2 ^ 8 = {potencia(2, 8)}")
    print(f"5! = {fatorial(5)}")
    print(f"√9 = {raiz_quadrada(9)}")
    print(f"√2.25 = {raiz_quadrada(2.25)}")
    print(f"média de [1,2,3,4,5] = {media([1, 2, 3, 4, 5])}")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--server":
        from src.health import serve
        serve()
    else:
        main()
