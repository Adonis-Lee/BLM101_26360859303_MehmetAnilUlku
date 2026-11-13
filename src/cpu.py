# Bu fonksiyon önce bir parametre istiyor bu değeri split ile ayırıyor.
# Ayırınca iki parça çıkıyor ilki opcode ikincisi operand.
# Eğer uzunluk 2 ise parts[1] değerimiz integer değerine dönüştürülüyor operand oluyor.
# Ama uzunluk 2 değilse bu sefer operand None oluyor.
# En sonda da fonksiyon bize opcode ve operandı döndürüyor.
def decode(instruction):
    parts = instruction.split()
    opcode = parts[0]

    if (len(parts) == 2):
        operand = int(parts[1])
    else:
        operand = None

    return opcode, operand


# Bu fonksiyona önce opcode, operand ve acc olmak üzere 3 parametre girmemiz gerekiyor.
# Bizim girdiğimiz opcode ve operand değerleri ile işlemler yaparak bu değerleri acc değişkenine aktarıyor
# "LOAD" herhangi bir işlem yapmaz acc için önceki değeri silip yerine yenisini koyar.
# Son olarak da bize acc değerini döndürüyor.
# Bu fonksiyon oluşturduğumuz CPU da ALU kısmını oluşturuyor.
def execute(opcode, operand, acc):
    if (opcode == "LOAD"):
        acc = operand

    elif (opcode == "ADD"):
        acc += operand

    elif (opcode == "SUB"):
        acc -= operand

    elif (opcode == "MUL"):
        acc *= operand

    return acc


print(decode("LOAD 10"))
print(decode("SUB -3"))
print(decode("HALT"))

print(execute("LOAD", 10, 0))
print(execute("ADD", 5, 10))
print(execute("SUB", 3, 15))
print(execute("MUL", 2, 12))