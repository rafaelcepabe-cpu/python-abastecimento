class Reservatorio:
    def __init__(self, capacidade):
        self.capacidade = capacidade
        self.nivel = 0

    def abastecer(self, litros):
        if self.nivel + litros > self.capacidade:
            print("\n⚠ Reservatório excede a capacidade máxima!")
        else:
            self.nivel += litros
            print(f"\n✅ {litros}L adicionados.")
    
    def consumir(self, litros):
        if litros > self.nivel:
            print("\n⚠ Água insuficiente no reservatório!")
        else:
            self.nivel -= litros
            print(f"\n🚰 {litros}L consumidos.")
    

    def status(self):
        print("\n===== STATUS DO RESERVATÓRIO =====")
        print(f"Capacidade Total: {self.capacidade}L")
        print(f"Nivel Atual: {self.nivel}L")

        porcentagem = (self.nivel / self.capacidade) * 100

        print(f"Nivel:{porcentagem:.1f}%")

        if porcentagem <= 20:
            print("⚠ ALERTA: Nível baixo!")
        elif porcentagem >= 90:
            print("⚠ ALERTA: Reservatório quase cheio!")

# Programa principal
capacidade = int(input("Digite a capacidade do reservatório (L): "))

resevatorio = Reservatorio(capacidade)

while True:
    print("\n===== SISTEMA DE ABASTECIMENTO =====")
    print("1 - Abastecer")
    print("2 - Consumir água")
    print("3 - Ver status")
    print("4 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        litros = int(input("Quantidade de litros: "))
        resevatorio.abastecer(litros)

    elif opcao == "2":
        litros = int(input("Quantidade consumida: "))
        resevatorio.consumir(litros)

    elif opcao == "3":
        resevatorio.status()

    elif opcao == "4":
        print("\nSistema encerrado")
        break

    else:
        print("\nOpção inválida!")

        
    
        