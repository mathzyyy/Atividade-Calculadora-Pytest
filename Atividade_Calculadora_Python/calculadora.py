class Calculadora:

    def soma(self, a , b):
        return a + b

    def subtracao (self, a, b):
        return a - b

    def multiplicacao (self, a, b):
        return a * b

    def divisao(self, a, b):
        if b == 0:
            raise ValueError ("Divisão por zero não permitida.")
        return a / b

    def potenciacao(self, a, b):
        return a ** b

    def raiz_quadrada (self, a):
        if a < 0:
            raise ValueError ("Raiz Quadrada por valor negativo não permitida.")
        return a ** 0.5

    def media (self, lista):
        if not lista:
            raise ValueError("A lista não pode estar vazia.")
        return sum(lista) / len(lista)

    def modulo (self, a):
        return abs(a)

    def percentual(self, parte, total):
        if total == 0:
            raise ValueError ("Total não pode ser zero.")
        return (parte / total) * 100