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


print(decode("LOAD 10"))
print(decode("SUB -3"))
print(decode("HALT"))