

class Clientes:
    def __init__(self, nome, email, plano):
        self.nome = nome
        self.email = email
        self.lista_planos = ["Basic", "Premium"]         # variavel criada dentro de funçao, nao pode ser usada fora. Para isso -> self.variavel
        if plano in self.lista_planos:
            self.plano = plano
        else:
            print("Plano Invalido")                     # Se. o plano nao for Baseic nem Primeum, da erro da Plano Invalido

    def mudar_plano(self, novo_plano):
        if novo_plano in self.lista_planos:
            self.plano = novo_plano
            print(f"Plano Alterado com Sucesso para {self.plano}")
            return True
        else:
            print("Plano Invalido")
            return False

    def ver_filme(self, filme, plano_filme):
        if self.plano == plano_filme:
            print(f"Filme {filme} assistido com sucesso")
        elif self.plano == "Premium":
            print(f"Filme {filme} assistido com sucesso")
        elif self.plano == "Basic" and plano_filme == "Premium":
            print(f"Upgrade para Premium para assistir o filme {filme}")
        else:
            print("Plano Invalido")


cliente = Clientes("Tiago", "tiago@email.com", "Premium")
print(cliente.mudar_plano("Basic"))

cliente.ver_filme("Matrix", "Premium")
print(cliente.mudar_plano("Premium"))
cliente.ver_filme("Matrix", "Premium")
