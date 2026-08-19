"""
Programa para coletar altura e gênero de 15 pessoas e apresentar:
- Maior e menor altura do grupo
- Média de altura dos homens (Masculino)
- Número de mulheres (Feminino)
"""

def main():
    total_pessoas = 15

    alturas = []
    generos = []

    for i in range(1, total_pessoas + 1):
        print(f"\n--- Pessoa {i} ---")

        # Validação da altura
        while True:
            try:
                altura = float(input("Digite a altura (em metros, ex: 1.75): "))
                if altura <= 0:
                    print("A altura deve ser um valor positivo. Tente novamente.")
                    continue
                break
            except ValueError:
                print("Valor inválido. Digite um número (ex: 1.75).")

        # Validação do gênero
        while True:
            genero = input("Digite o gênero (M - Masculino / F - Feminino): ").strip().upper()
            if genero in ("M", "F"):
                break
            print("Opção inválida. Digite apenas 'M' ou 'F'.")

        alturas.append(altura)
        generos.append(genero)

    # Cálculo dos resultados
    maior_altura = max(alturas)
    menor_altura = min(alturas)

    alturas_masculino = [alturas[i] for i in range(total_pessoas) if generos[i] == "M"]
    media_masculino = sum(alturas_masculino) / len(alturas_masculino) if alturas_masculino else 0

    total_feminino = generos.count("F")

    # Apresentação dos resultados
    print("\n===== RESULTADOS =====")
    print(f"Maior altura do grupo: {maior_altura:.2f} m")
    print(f"Menor altura do grupo: {menor_altura:.2f} m")

    if alturas_masculino:
        print(f"Média de altura dos homens: {media_masculino:.2f} m")
    else:
        print("Não há pessoas do gênero Masculino no grupo.")



    print(f"Número de pessoas do gênero Feminino: {total_feminino}")
if __name__ == "__main__":
    main()
== RESULTADOS ==
Maior altura do grupo: 3.44 m
Menor altura do grupo: 1.12 m
Média de altura dos homens: 1.54 m
Número de pessoas do gênero Feminino: 3
