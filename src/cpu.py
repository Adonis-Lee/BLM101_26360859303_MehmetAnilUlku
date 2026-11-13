# Bu fonksiyon önce bir parametre istiyor bu değeri split ile ayırıyor.
# Ayırınca iki parça çıkıyor ilki opcode ikincisi operand.
# Eğer uzunluk 2 ise parts[1] değerimiz integer değerine dönüştürülüyor operand oluyor.
# Ama uzunluk 2 değilse bu sefer operand None oluyor.
# En sonda da fonksiyon bize opcode ve operandı döndürüyor.
def decode(instruction):
    parts = instruction.split()    # Parametreyi parçalara ayırır.
    opcode = parts[0]              # İlk parçasını opcode değişkenine atar.

    if (len(parts) == 2):          # Eğer uzunluk 2 ise aşağıdaki işlemi yapar.
        operand = int(parts[1])    # İkinci parçayı operand değişkenine atar
    else:
        operand = None             # Eğer uzunluk 2den farklıysa o zaman operand herhangi bi değer almaz.

    return opcode, operand         # Fonksiyon en son bize 2 değer döndürür. Opcode ve operand.


# Bu fonksiyona önce opcode, operand ve acc olmak üzere 3 parametre girmemiz gerekiyor.
# Bizim girdiğimiz opcode ve operand değerleri ile işlemler yaparak bu değerleri acc değişkenine aktarıyor
# "LOAD" herhangi bir işlem yapmaz acc için önceki değeri silip yerine yenisini koyar.
# Son olarak da bize acc değerini döndürüyor.
# Bu fonksiyon oluşturduğumuz CPU da ALU kısmını oluşturuyor.
def execute(opcode, operand, acc):
    if (opcode == "LOAD"):         # Eğer opcode "LOAD" ise aşağıdaki işlemleri yaparız.
        acc = operand              # ACC yeni değeri operand olarak atanır.

    elif (opcode == "ADD"):        # Eğer opcode "ADD" ise aşağıdaki işlemleri yaparız.
        acc += operand             # ACC değeri operand değeri ile toplanır.

    elif (opcode == "SUB"):        # Eğer opcode "Sub" ise aşağıdaki işlemleri yaparız.
        acc -= operand             # ACC değerinden operand değeri çıkartılır.

    elif (opcode == "MUL"):        # Eğer opcode "MUL" ise aşağıdaki işlemleri yaparız.
        acc *= operand             # ACC değeri ile operand değeri çarpılır.

    return acc                     # En son fonksiyon bize ACC değerini döndürür.


# Bu fonksiyon önce fetch ediyor sonra decode en sonda da execute ediyor.
# Parametre olarak bir liste yani komutların listesini giriyoruz. (CPU nun belleği)
# pc ve acc değeri 0 olarak atandı.
# PC = program counter demek, ACC = Akümülatör demek.
# Fetch: IR değerinin atanması ve pc değerinin arttırılması.
# Decode: Burda IRdeki komutu opcode ve operandları ayırıp başka bir değişkenlere atıyoruz.
# Execute: ALU çağrılır ve işlemin sonucu ACC ye yazılır.
# "HALT" komutu ile sonsuz döngüden çıkılıyor.
# En son durum raporu olarak ekrana PC ve ACC değerleri yazılıyor.
# NOT!!: PC değeri verilen dökümanda farklı gözükse de bu projede ders slaytlarındaki mantığı kullandım
# Yani dökümandaki pc değeri az önceki çalışan komutun adresini gösteriyor.
# Benim kodumda ise sıradaki komutun adresi gösteriyor.
def run(memory):
    pc = 0
    acc = 0

    while True:
        # --- FETCH --- #
        IR = memory[pc]
        pc += 1

        # --- DECODE --- #
        opcode_IR, operand_IR = decode(IR)

        # --- EXECUTE --- #
        if (opcode_IR == "HALT"):
            print("Program is stopped")
            break

        acc = execute(opcode_IR, operand_IR, acc)

        # --- REPORT --- #
        print(f"PC: {pc} | ACC: {acc}")
