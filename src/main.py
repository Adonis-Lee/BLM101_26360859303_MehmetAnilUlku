from cpu import run, is_Valid

# Bu fonksiyon kullanıcıdan "HALT" girilene kadar sonsuz kere komut ister.
# "HALT" komutu sonsuz döngüyü sonlandırır.
# is_Valid() fonksiyonu ile kullanıcının girdiği değerleri kontrol eder.
# Kullanıcının girdiği komutları önce büyük harfe çevirir ve geçerliyse memory adlı listeye ekler.
# En sonda da tüm işlemleri yapınca while döngüsünden çıkıp return olarak memory listesini elde ediyoruz.
# Bu fonksiyonu mainde yazmamızın nedeni kullanıcıdan değer alıyoruz ve bu işi CPU yapamaz.ha
def read_program():
    memory = []
    while True:
        userData = input("Enter your command: ")
        userData = userData.strip().upper()
        if not (is_Valid(userData)):
            print("Please try again!!!")
            continue

        memory.append(userData)

        if userData == "HALT":
            break

    return memory


program = read_program()
run(program)