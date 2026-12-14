print("\nEscolha uma opção de conversão:\n")

print("[1] Fahrenheit  → Celsius")
print("[2] Celsius     → Fahrenheit")
print("[3] Celsius     → Kelvin")
print("[4] Kelvin      → Celsius")
print("[5] Fahrenheit  → Kelvin")
print("[6] Kelvin      → Fahrenheit")
print("[7] Celsius     →  RØmer  ")
print("[8] RØmer       → Celsius")
print("[9] Celsius     →  Newton  ")
print("[10] Newton     → Celsius")
print("[11] Celsius    →  Delisle")
print("[12] Delisle    →  Celsius")
print("[13] Celsius    →  Réaumur")
print("[14] Réaumur    →  Celsius")
print("[15] Celsius    →  Rankine")
print("[16] Rankine    →  Celsius")
print("Celsius → Fahrenheit → Kelvin → RØmer → Newton → Delisle → Réaumur → Rankine")


print("-" * 45)

opcao = int(input("Digite o número da opção desejada: "))

print("-" * 45)

if opcao == 1:
    fahrenheit = float(input("Digite a temperatura em Fahrenheit: "))
    celsius = ((fahrenheit - 32) * 5) / 9
    print(f"\nResultado: {celsius:.2f} °C")

elif opcao == 2:
    celsius = float(input("Digite a temperatura em Celsius: "))
    fahrenheit = (celsius * 9) / 5 + 32
    print(f"\nResultado: {fahrenheit:.2f} °F")

elif opcao == 3:
    celsius = float(input("Digite a temperatura em Celsius: "))
    kelvin = celsius + 273.15
    print(f"\nResultado: {kelvin:.2f} K")

elif opcao == 4:
    kelvin = float(input("Digite a temperatura em Kelvin: "))
    celsius = kelvin - 273.15
    print(f"\nResultado: {celsius:.2f} °C")

elif opcao == 5:
    fahrenheit = float(input("Digite a temperatura em Fahrenheit: "))
    kelvin = (fahrenheit - 32) * 5 / 9 + 273.15
    print(f"\nResultado: {kelvin:.2f} K")

elif opcao == 6:
    kelvin = float(input("Digite a temperatura em Kelvin: "))
    fahrenheit = (kelvin - 273.15) * 9 / 5 + 32
    print(f"\nResultado: {fahrenheit:.2f} °F")

elif opcao == 7:
    celsius = float(input("Digite a temperatura em Celsius: "))
    romer = (celsius * 21) / 40 + 7.5
    print(f"\nResultado: {romer:.2f} °Rø")

elif opcao == 8:
    romer = float(input("Digite a temperatura em RØmer: "))
    celsius = (romer - 7.5) * 40 / 21
    print(f"\nResultado: {celsius:.2f} °C")

elif opcao == 9:
    celsius = float(input("Digite a temperatura em Celsius: "))
    newton = celsius * 33 / 100
    print(f"\nResultado: {newton:.2f} °N")

elif opcao == 10:
    newton = float(input("Digite a temperatura em Newton: "))
    celsius = newton * 100 / 33
    print(f"\nResultado: {celsius:.2f} °C")

elif opcao == 11:
    celsius = float(input("Digite a temperatura em Celsius: "))
    delisle = (100 - celsius) * 3 / 2
    print(f"\nResultado: {delisle:.2f} °De")

elif opcao == 12:
    delisle = float(input("Digite a temperatura em Delisle: "))
    celsius = 100 - (delisle * 2 / 3)
    print(f"\nResultado: {celsius:.2f} °C")

elif opcao == 13:
    celsius = float(input("Digite a temperatura em Celsius: "))
    reaumur = celsius * 4 / 5
    print(f"\nResultado: {reaumur:.2f} °Ré")

elif opcao == 14:
    reaumur = float(input("Digite a temperatura em Réaumur: "))
    celsius = reaumur * 5 / 4
    print(f"\nResultado: {celsius:.2f} °C")

elif opcao == 15:
    celsius = float(input("Digite a temperatura em Celsius: "))
    rankine = (celsius + 273.15) * 9 / 5
    print(f"\nResultado: {rankine:.2f} °R")

elif opcao == 16:
    rankine = float(input("Digite a temperatura em Rankine: "))
    celsius = (rankine - 491.67) * 5 / 9
    print(f"\nResultado: {celsius:.2f} °C")

else:
    print("Opção inválida! Escolha um número entre 1 e 16.")

print("       Obrigado por utilizar!")