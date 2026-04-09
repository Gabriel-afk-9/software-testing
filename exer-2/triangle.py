def triangle (value1, value2, value3):
    value1 + value2 > value3 and value2 + value3 > value1 and value1 + value3 > value2

def type_triangle (value1, value2, value3):
    if triangle (value1,value2,value3):
        if (value1 <= 0) or (value2 <= 0)or (value3 <= 0):
            return 0 #incorreto

        if value1 == value2 == value3:
            return 1 #equilatero
    
        elif (value1 != value2) and (value2 != value3) and (value3 != value1):
            return 2 #escaleno
    
        else:
            return 3 #isosceles

side1 = int(input("Digite o 1° lado: "))
side2 = int(input("Digite o 2° lado: "))
side3 = int(input("Digite o 3° lado: "))

result = type_triangle(side1, side2, side3)
print(f"Tipo: {result}")
