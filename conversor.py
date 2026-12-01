
fahrenheit = float(input("Digite a temperatura em Fahrenheit: "))

celsius = ((fahrenheit - 32) * 5) / 9

print(f"Temperatura em Celsius: {celsius:.2f} °C")

opcao = int(input("Escolha a conversão "
"(1 - Fahrenheit para Celsius | 2 - Celsius para Fahrenheit): "))

if opcao == 1:
    fahrenheit = float(input("Digite a temperatura em Fahrenheit: "))
    celsius = ((fahrenheit - 32) * 5) / 9
    print(f"Temperatura em Celsius: {celsius:.2f} °C")

elif opcao == 2:
    celsius = float(input("Digite a temperatura em Celsius: "))
    fahrenheit = (celsius * 9) / 5 + 32
    print(f"Temperatura em Fahrenheit: {fahrenheit:.2f} °F")

else:
    print("Opção inválida.")