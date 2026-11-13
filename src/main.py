
#  Bu fonksiyon kullanıcıdan "HALT" girilene kadar sonsuz kere komut ister.
# "HALT" komutu sonsuz döngüyü sonlandırır.
# Kullanıcının girdiği komutları önce büyük harfe çevirir ve memory adlı listeye ekler.
# En sonda da tüm işlemleri yapınca while döngüsünden çıkıp return olarak memory listesini elde ediyoruz.
def read_program():
    memory = []
    while True:
        userData = input("Enter your command: ")
        userData = userData.strip().upper()
        memory.append(userData)
        if userData == "HALT":
            break

    return memory


program = read_program()
print(program)