# Variables

my_string_variable = 'My String variable'
print(my_string_variable)

my_int_variable = 5
print(my_int_variable)

my_int_to_str_variable = str(my_int_variable)
print(my_int_to_str_variable)
print(type(my_int_to_str_variable))

my_bool_variable = False
print(my_bool_variable)

#Concatenación de variables en un print
print(my_string_variable, my_int_variable, my_bool_variable)
print("Este es el valor de: ", my_bool_variable)


#Funciones del Sistema
print(len(my_string_variable))

#Varialbes en una sola linea
name, surname, alias, age = "Brais", "Moure", "MoureDe", 35
print("Me llamo:", name, surname,". Miedad es:", age, "y mi alias es", alias)


#Inputs

# name = input('¿Cuál es tu nombre?')
# age = input('¿Cuántos años tienes? ')

print(name)
print(age)

# Cambiamos su tipo
name = 35
age = "Brais"
print(name)
print(age)

# Forzamos el tipo
addres: str = "Mi dirección"
addres = 32
print(type(addres))