numero_usuario = float(input("Digite um número: "))

if numero_usuario > 0:
    print(f"O número {numero_usuario} é positivo.")
elif numero_usuario < 0:
    print(f"O número {numero_usuario} é negativo.")
else:
    print(f"O número {numero_usuario} é zero.")