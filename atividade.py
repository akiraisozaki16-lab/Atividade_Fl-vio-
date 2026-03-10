#Henrique Akira Isozaki Kuno
#Programa que converte Celsius em Kelvin 5 vezes
x = range(1,6)
for c in x:
    c=float(input("Insira o valor da temperatura em graus celsius: "))
    k=c+273
    print("A temperatura de %0.2f °C em Kelvin é %0.2f k" %(c,k))