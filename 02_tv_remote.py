class ComandoTv:                    # ComandoTv = nome de classe                
   
    # Caracteristicas:
    #     - cor
    #     - tamanho
    #     - marca
    # Metodos:
    #     - ligar
    #     - desligar
    #     - mudar_canal
    #     - mudar_volume

    # Exemmplo de classe com atributos e metodos
    def __init__(self, cor, tamanho, marca):                     # __init__ = metodo para inicializar a classe      # self = referencia a instancia da classe
        self.cor = cor                                           # cor, tamanho, marca = atributos da classe
        self.tamanho = tamanho
        self.marca = marca 

    # Metodos da Classe
    def mudar_canal(self, setas):
        if setas == "cima":
            print("Proximo Canal")
        elif setas == "baixo":
            print("Canal Anterior")

    def mudar_volume(self, maismenos):
            if maismenos == "mais":
                print("Aumento o Som")
            elif maismenos == "menos":
                print("Diminui o Som")
    

comando_tv = ComandoTv("Preto", "Grande", "Samsung")    
print(comando_tv.cor)
print(comando_tv.tamanho)
print(comando_tv.marca)

comando_tv.mudar_canal("cima")

comando_tv.mudar_volume("menos")
