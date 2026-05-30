from abc import ABC, abstractmethod

class Usuario(ABC):
    """Classe base abstrata para todos os tipos de usuários"""
    def __init__(self, nome, cpf, senha, saldo=0.0):
        self.nome = nome
        self.cpf = cpf
        self._senha = senha # Usando 1 underline (protegido) para as filhas poderem acessar
        self._saldo = saldo 

    def depositar(self, valor):
        """adiciona dinheiro na conta"""
        if valor > 0:
            self._saldo += valor
            print(f"\n✅ Depósito de R${valor:.2f} realizado com sucesso!")
        else:
            print("\n❌ Deposite um valor acima de 0 reais.")

    @property
    def saldo(self):
        return self._saldo

    @abstractmethod
    def saque(self, valor):
        """O saque muda dependendo do tipo de conta, por isso é abstrato"""
        pass

    def extrato(self):
        """Método comum para todos os usuários"""
        # Faltava a formatação {} na sua f-string original
        return f"Seu saldo atual é de R${self.saldo:.2f}"
    
class User_Base(Usuario):
    def __init__(self, nome, cpf, senha, saldo=0.0):
        super().__init__(nome, cpf, senha, saldo)

    def saque(self, valor):
        if valor > 0:
            if valor <= self._saldo:
                self._saldo -= valor
                print(f"\n✅ Saque de R${valor:.2f} aprovado!")
            else:
                print(f"\n❌ Valor insuficiente! Escolha um valor menor ou igual a R${self._saldo:.2f}")
        else:
            print("\n❌ Saques com valor de 0 reais indisponíveis.")

class User_Premium(Usuario):
    def __init__(self, nome, cpf, senha, saldo=0.0, limite=100.0):
        super().__init__(nome, cpf, senha, saldo)
        self._limite = limite

    @property
    def limite(self):
        return self._limite
    
    @limite.setter
    def limite(self, valor):
        if valor < 0:
            print("\n❌ Não tem como inserir limite negativo.")
        else:
            self._limite = valor

    def saque(self, valor):
        # A lógica correta: o saldo pode ficar negativo até estourar o limite
        saldo_disponivel = self._saldo + self._limite
        
        if valor > 0:
            if valor <= saldo_disponivel:
                self._saldo -= valor # Saldo pode ficar negativo sem problemas
                print(f"\n✅ Saque Premium de R${valor:.2f} aprovado!")
            else:
                print(f"\n❌ Limite estourado! Seu saldo total (com limite) é de R${saldo_disponivel:.2f}")
        else:
            print("\n❌ Saques com valor de 0 reais indisponíveis.")


# --- Lógica do Sistema ---

banco_de_usuarios = {}

def criar_usuario():
    nome = input("Qual o nome a ser cadastrado? ")
    cpf = input("Qual o CPF a ser cadastrado? ")
    
    if cpf in banco_de_usuarios:
        print("\n❌ CPF já registrado no sistema.")
        return
    
    senha = input("Qual a senha a ser registrada? ")
    answer = input("Qual o tipo de cliente? Digite [B] para Base e [P] para Premium: ").upper()

    if answer == "B":
        new_user = User_Base(nome, cpf, senha)
        banco_de_usuarios[cpf] = new_user
        print(f"\n✅ Cliente Base '{nome}' registrado com sucesso!")

    elif answer == "P":
        new_user = User_Premium(nome, cpf, senha)
        banco_de_usuarios[cpf] = new_user
        print(f"\n✅ Cliente Premium '{nome}' registrado com sucesso!")
    
    else:
        print("\n❌ Comando inválido. Usuário não criado.")
def main():
    print("=" * 40)
    print("Bem-vindo ao sistema bancário Luiza Labs!")
    print("=" * 40)
    while True:
        menu = input("""
================ MENU ================
[nu] Novo usuário
[d]  Depositar
[s]  Sacar
[e]  Extrato
[q]  Sair
======================================        
=> """).lower()
        if menu == "nu":
            criar_usuario()
        elif menu in ["d", "s", "e"]:
            cpf_login = input("Digite seu CPF para acessar a conta: ")
            if cpf_login in banco_de_usuarios:
                usuario_logado = banco_de_usuarios[cpf_login]
                if menu == "d":
                    valor = float(input("Quanto deseja depositar? R$"))
                    usuario_logado.depositar(valor)
                elif menu == "s":
                    valor = float(input("Quanto deseja sacar? R$"))
                    usuario_logado.saque(valor)
                elif menu == "e":
                    print(f"\n🧾 {usuario_logado.extrato()}")
            else:
                print("\n❌ CPF não encontrado no sistema.")
                
        elif menu == "q":
            print("\nSaindo do sistema. Até logo!")
            break
            
        else:
            print("\n❌ Opção inválida, tente novamente.")

# Roda o programa
if __name__ == "__main__":
    main()