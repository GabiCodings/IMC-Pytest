peso = 80
altura = 1.80

def calculo_imc (altura, peso):
   altura_vezes = altura*altura
   imc = round(peso/altura_vezes, 2)
   return imc


def class_imc (imc):
    if (imc < 18.5 and imc > 0):
        return"Abaixo do Peso"
    elif (18.5 <= imc < 25):
        return"Peso normal"
    elif (25 <= imc < 30):
        return "Sobre peso"
    elif (30 <= imc < 35):
        return"Obesidade grau 1"
    elif (35 <= imc < 40):
        return"Obesidade grau 2"
    elif (imc >= 40):
        return"Obesidade grau 3"
    elif (imc <= 0):
        return"Peso ou altura Invalidos"

imc = calculo_imc(altura, peso)
print(class_imc(imc))