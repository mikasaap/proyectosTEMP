import time
print("Hola Mundo desde python")

age=23
height=1.60
flag= True
name="Miguel David"
print("Mi nombre es:", name)
print("Mi edad es:", age)
print("Estoy vivo:", flag )
#Segunda forma de imprimir variables
print(f'\nMi nombre es: "{name}"\n Mi edad es: {age}\n Estoy vivo: {flag}\n')
frutas=["banana","sandia","uva","coco","papaya"]
for fruta in frutas:
    print(fruta)
    time.sleep(1) 

nombre = input("Ingresa tu nombre: ")
edad = int(input("Ingresa tu edad: "))
altura = float(input("Ingresa tu altura: "))
bandera = bool(input("Estas bien ingresa True or False: "))

print(f'Hola {nombre} tu edad es {edad} tu altura {altura} y tu estado es {bandera}')