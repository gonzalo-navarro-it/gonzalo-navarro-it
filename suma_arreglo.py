# Suma de arreglo
nums = []
for i in range(0, 5):
    nums.append(int(input("Ingresa numeros:")))
suma = 0
for i in nums:
    suma = suma + i
print("La suma es: ", suma)