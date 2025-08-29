def conversoes():
    print("Escolha o sistema numérico que deseja converter:")
    print("1- Decimal")
    print("2- Binário")
    print("3- Octal")
    print("4- Hexadecimal")
    escolherConversao = input("")
    if escolherConversao == "1":
        numeroDecimal = int(input("Digite o número decimal que deseja converter: "))
        print(f"Binário: {bin(numeroDecimal)[2:]}")
        print(f"Octal: {oct(numeroDecimal)[2:]}")
        print(f"Hexadecimal: {hex(numeroDecimal)[2:].upper()}")
        continuarConversoes()
    elif escolherConversao == "2":
        numeroBinario = input("Digite o número binário que deseja converter: ")
        if "0" not in numeroBinario or "1" not in numeroBinario:
            print("Opção inválida, em binário só é permitido 0 (zero) e 1 (um)")
            continuarConversoes()
        else:
            decimal = int(numeroBinario, 2)
            print(f"Decimal: {decimal}")
            print(f"Octal: {oct(decimal)[2:]}")
            print(f"Hexadecimal: {hex(decimal)[2:].upper()}")
            continuarConversoes()
    elif escolherConversao == "3":
        numeroOctal = input("Digite o número octal que deseja converter: ")
        if '9' in numeroOctal or '8' in numeroOctal:
            print("Não é possível converter esse número pois não existe na contagem octal")
            continuarConversoes()
        else:
            decimal = int(numeroOctal, 8)
            print(f"Decimal: {decimal}")
            print(f"Binário: {bin(decimal)[2:]}")
            print(f"Hexadecimal: {hex(decimal)[2:].upper()}")
            continuarConversoes()
    elif escolherConversao == "4":
        numeroHexadecimal = input("Digite o número hexadecimal que deseja converter: ")
        decimal = int(numeroHexadecimal, 16)
        print(f"Decimal: {decimal}")
        print(f"Binário: {bin(decimal)[2:]}")
        print(f"Octal: {oct(decimal)[2:]}")
        continuarConversoes()
    else:
        print("Opção inválida. Tente novamente.")
        conversoes()
def continuarConversoes():
    print("Deseja fazer outra conversão? (s/n)")
    resposta = input("").lower()
    if resposta == "s":
        conversoes()
    elif resposta == "n":
        print("Deseja voltar ao menu principal? (s/n)")
        respostaMenu = input("").lower()
        if respostaMenu == "s":
            menu()
        elif respostaMenu == "n":
            print("Obrigado por usar o programa. Até mais!")
    else:
        print("Opção inválida. Tente novamente.")
        continuarConversoes()
def contagem():
    print("Escolha um sistema numérico para saber os 100 primeiros números:")
    print("1- Decimal")
    print("2- Binário") 
    print("3- Octal")
    print("4- Hexadecimal")
    print("5- Voltar ao menu")
    print("6- Sair")
    escolherContagem = input("")
    if escolherContagem == "1":
        for i in range(0, 101):
            if i < 100:
                print(i, end=" - ")
            else:
                print(i, end=".\n")
                contagem()
    elif escolherContagem == "2":
        for i in range(0, 101):
            if i < 100:
                print(bin(i)[2:], end=" - ")
            else:
                print(bin(i)[2:], end=".\n")
                contagem()
    elif escolherContagem == "3":
        for i in range(0, 101):
            if i < 100:
                print(oct(i)[2:], end=" - ")
            else:
                print(oct(i)[2:], end=".\n")
                contagem()
    elif escolherContagem == "4":
        for i in range(0, 101):
            if i < 100:
                print(hex(i)[2:], end=" - ")
            else:
                print(hex(i)[2:], end=".\n")
                contagem()
    elif escolherContagem == "5":
        menu()
    elif escolherContagem == "6":
        print("Obrigado por usar o programa!")
    else:
        print("Opção inválida, digite uma das opções válidas:")
        contagem()
def definicao():
    print("EScolha qual definição você quer ler: ")
    print("1- Decimal")
    print("2- Binário")
    print("3- Octal")
    print("4- Hexadecimal")
    print("5- Voltar ao menu")
    print("6- Sair")
    escolherDefinicao = input("")
    if escolherDefinicao == "1":
        texto = """1. Sistema Decimal (base 10)
É o sistema numérico que usamos no dia a dia. Possui 10 símbolos: 0, 1, 2, 3, 4, 5, 6, 7, 8 e 9.
Cada posição de um número representa uma potência de 10, dependendo da sua posição (unidades, dezenas, centenas...).
É chamado de base 10 porque cada casa vale 10 vezes mais que a da direita."""
        print(texto)
        definicao()
    if escolherDefinicao == "2":
        texto = '''Sistema Binário (base 2)
É o sistema usado pelos computadores.
Possui 2 símbolos: 0 e 1.
Cada posição de um número representa uma potência de 2 (1, 2, 4, 8, 16…).
É chamado de base 2 porque cada casa vale 2 vezes mais que a da direita.'''
        print(texto)
        definicao()
    if escolherDefinicao == "3":
        texto = '''Sistema Octal (base 8)
É um sistema numérico usado principalmente em computação.
Possui 8 símbolos: 0, 1, 2, 3, 4, 5, 6 e 7.
Cada posição de um número representa uma potência de 8 (1, 8, 64, 512…).
É chamado de base 8 porque cada casa vale 8 vezes mais que a da direita.
Cada dígito octal pode ser representado por 3 bits binários.'''
        print(texto)
        definicao()
    if escolherDefinicao == "4":
        texto = '''Sistema Hexadecimal (base 16)
É muito usado em programação, cores, endereços de memória, etc.
Possui 16 símbolos:
0, 1, 2, 3, 4, 5, 6, 7, 8, 9, A, B, C, D, E, F
(onde A=10, B=11, C=12, D=13, E=14, F=15)
Cada posição de um número representa uma potência de 16 (1, 16, 256, 4096…).
É chamado de base 16 porque cada casa vale 16 vezes mais que a da direita.'''
        print(texto)
        definicao()  
    if escolherDefinicao == "5":
        menu()
    if escolherDefinicao == "6":
        print("Obrigado por usar o programa!")
    else:
        print("Opção inválida, digite uma opção válida.")
        definicao()
def menu():
    print("Escolha uma das opções abaixo para prosseguir:")
    print("1- Conversões ")
    print("2- Contagem")
    print("3- Definições")
    print("4- Informações sobre o trabalho")
    print("5- Aplicações e exemplos")
    print("6- Sair")
    opcao = input("")
    if opcao == "1":
        conversoes()
    
    elif opcao == "2":
        contagem()
    
    elif opcao == "3":
        definicao()
    elif opcao == "4":
        print('''
██████████████████████████████████████████████████████████████████████████████████████████
█                                                                                        █
█    ███████████████████████████████████████████████████████████████████████████████    █
█    █                      SISTEMAS NUMÉRICOS EM PYTHON                           █    █
█    █                           CIÊNCIA DA COMPUTAÇÃO                             █    █
█    ███████████████████████████████████████████████████████████████████████████████    █
█                                                                                        █
█       ╔══════════════════════════════════════════════════════════════════════╗        █
█       ║                         COMPUTADOR DIGITAL                          ║        █
█       ╠══════════════════════════════════════════════════════════════════════╣        █
█       ║  ████████████████████████████████████████████████████████████████  ║        █
█       ║  █ ┌─────────────────────────────────────────────────────────────┐ █  ║        █
█       ║  █ │  CONVERSÕES ENTRE SISTEMAS NUMÉRICOS                      │ █  ║        █
█       ║  █ │  ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐          │ █  ║        █
█       ║  █ │  │ BINÁRIO │ │ DECIMAL │ │  OCTAL  │ │  HEXA   │          │ █  ║        █
█       ║  █ │  │  (base  │ │ (base   │ │ (base   │ │ (base   │          │ █  ║        █
█       ║  █ │  │    2)   │ │   10)   │ │   8)    │ │  16)    │          │ █  ║        █
█       ║  █ │  └─────────┘ └─────────┘ └─────────┘ └─────────┘          │ █  ║        █
█       ║  █ │                                                           │ █  ║        █
█       ║  █ │  Exemplo: 42 (decimal)                                    │ █  ║        █
█       ║  █ │  ▶ Binário:     101010                                     │ █  ║        █
█       ║  █ │  ▶ Octal:       52                                         │ █  ║        █
█       ║  █ │  ▶ Hexadecimal: 2A                                         │ █  ║        █
█       ║  █ │                                                           │ █  ║        █
█       ║  █ │  Status: [████████████████████████████████] 100% ✓        │ █  ║        █
█       ║  █ └─────────────────────────────────────────────────────────────┘ █  ║        █
█       ║  ████████████████████████████████████████████████████████████████  ║        █
█       ║                                                                  ║        █
█       ║  ┌───┐ ┌───┐ ┌───┐ ┌───┐ ┌───┐ ┌───┐ ┌───┐ ┌───┐ ┌───┐ ┌───┐  ║        █
█       ║  │ Q │ │ W │ │ E │ │ R │ │ T │ │ Y │ │ U │ │ I │ │ O │ │ P │  ║        █
█       ║  └───┘ └───┘ └───┘ └───┘ └───┘ └───┘ └───┘ └───┘ └───┘ └───┘  ║        █
█       ║   ┌───┐ ┌───┐ ┌───┐ ┌───┐ ┌───┐ ┌───┐ ┌───┐ ┌───┐ ┌───┐      ║        █
█       ║   │ A │ │ S │ │ D │ │ F │ │ G │ │ H │ │ J │ │ K │ │ L │      ║        █
█       ║   └───┘ └───┘ └───┘ └───┘ └───┘ └───┘ └───┘ └───┘ └───┘      ║        █
█       ║     ┌───┐ ┌───┐ ┌───┐ ┌───┐ ┌───┐ ┌───┐ ┌───┐                ║        █
█       ║     │ Z │ │ X │ │ C │ │ V │ │ B │ │ N │ │ M │                ║        █
█       ║     └───┘ └───┘ └───┘ └───┘ └───┘ └───┘ └───┘                ║        █
█       ║         ┌─────────────────────────────────┐                    ║        █
█       ║         │         SPACEBAR               │                    ║        █
█       ║         └─────────────────────────────────┘                    ║        █
█       ╚══════════════════════════════════════════════════════════════════════╝        █
█                                                                                        █
█  ╔════════════════════════════════════════════════════════════════════════════════╗  █
█  ║                            DETALHES DO PROJETO                                ║  █
█  ╠════════════════════════════════════════════════════════════════════════════════╣  █
█  ║                                                                                ║  █
█  ║  🎓 CURSO: Ciência da Computação                                              ║  █
█  ║                                                                                ║  █
█  ║  👥 EQUIPE DE DESENVOLVIMENTO:                                                 ║  █
█  ║      ╭─────────────────────────────────────────────────────────────────────╮    ║  █
█  ║      │  ▶ Guilherme Eloi    │ RA: 102510158  │ 🔧 Júnior                  │   ║  █
█  ║      │  ▶ Bernardo Militão  │ RA: 102511803  │ 🧮 Pleno                   │   ║  █
█  ║      │  ▶ Kaique Rafael     │ RA: 102511794  │ 🎨 Sênior                  │  ║  █  
█  ║      ╰─────────────────────────────────────────────────────────────────────╯    ║  █
█  ║                                                                                ║  █
█  ║  🔢 SISTEMAS NÚMERICOS IMPLEMENTADOS:                                           ║  █
█  ║      ┏━━━━━━━━━━━━━┳━━━━━━━━━━━━━┳━━━━━━━━━━━━━┳━━━━━━━━━━━━━┓                ║  █
█  ║      ┃   BINÁRIO   ┃   DECIMAL   ┃    OCTAL    ┃HEXADECIMAL ┃                ║  █
█  ║      ┣━━━━━━━━━━━━━╋━━━━━━━━━━━━━╋━━━━━━━━━━━━━╋━━━━━━━━━━━━━┫                ║  █
█  ║      ┃ Base 2      ┃ Base 10     ┃ Base 8      ┃ Base 16    ┃                ║  █
█  ║      ┃ 0,1         ┃ 0-9         ┃ 0-7         ┃ 0-9,A-F    ┃                ║  █
█  ║      ┃ 11111111    ┃ 255         ┃ 377         ┃ FF         ┃                ║  █
█  ║      ┗━━━━━━━━━━━━━┻━━━━━━━━━━━━━┻━━━━━━━━━━━━━┻━━━━━━━━━━━━━┛                ║  █
█  ║                                                                                ║  █
█  ║  ⚙️ ESPECIFICAÇÕES TÉCNICAS:                                                  ║  █
█  ║      • Linguagem: Python 3.x (Puro, sem bibliotecas externas)               ║  █
█  ║      • Interface: Terminal/Console                                            ║  █
█  ║      • Funcionalidades: Conversão bidirecional entre todos os sistemas         ║  █
█  ║                                                                                 ║  █
█  ║                                                                                ║  █
█  ║  ⏱️ DESENVOLVIMENTO:                                                           ║  █
█  ║      • Tempo total: 2 horas                                                   ║  █
█  ║                                                                                ║  █
█  ║                                                                                ║  █
█  ║                                                                                ║  █
█  ╚════════════════════════════════════════════════════════════════════════════════╝  █
█  ════════════════════════════════════════════════════════════════════════════════════ █
█                                                                                        █
█    ███████╗██╗███╗   ██╗ █████╗ ██╗     ██╗███████╗ █████╗ ██████╗  ██████╗         █
█    ██╔════╝██║████╗  ██║██╔══██╗██║     ██║╚══███╔╝██╔══██╗██╔══██╗██╔═══██╗        █
█    █████╗  ██║██╔██╗ ██║███████║██║     ██║  ███╔╝ ███████║██║  ██║██║   ██║        █
█    ██╔══╝  ██║██║╚██╗██║██╔══██║██║     ██║ ███╔╝  ██╔══██║██║  ██║██║   ██║        █
█    ██║     ██║██║ ╚████║██║  ██║███████╗██║███████╗██║  ██║██████╔╝╚██████╔╝        █
█    ╚═╝     ╚═╝╚═╝  ╚═══╝╚═╝  ╚═╝╚══════╝╚═╝╚══════╝╚═╝  ╚═╝╚═════╝  ╚═════╝         █
█                                                                                        █
██████████████████████████████████████████████████████████████████████████████████████████''')
        menu()
    elif opcao == "5":
        print('''
              *SISTEMAS NÚMERICOS*

Decimal → Binário (Exemplo):
42 → Binário
42 / 2 = 21 portanto resto 0, então adicionamos 0
21 / 2 = 10 e resta 1, portanto adicionamos 1 (10)
10 / 2 = 5 resto 0, adicionamos 0 (010)
5 / 2 = 2 resto 1, adicionamos 1 (1010)
2 / 2 = 1 resto 0, adicionamos 0 (01010)
1 / 2 = 0 resto 1 (pois não é divisível), adicionamos 1 (101010)
Número 42 em binário é 101010.

Binário → Decimal (Exemplo):
101010 → Decimal
Para isso preciso considerar uma lista númerica partindo de 0
5 4 3 2 1 0
1 0 1 0 1 0
Consideramos a lista como potência e cada algarismo como 2:
2⁵ x 2⁴ x 2³ x 2² x 2¹ x 2⁰
32  16    8     4     2      1
Agora multiplicamos de acordo com o binário:
1 0 1 0 1 0 
        x
32 16 8 4 2 1 
32x1 + 16x0 + 8x1 + 4x0 + 2x1 + 1x0
32 + 0 + 8 + 0 +2 + 0 = 42

Decimal → Octal (Exemplo):
Obs: Octal se conta somente de 0 a 7 (8 algarismos)
42 → Octal
42 / 8 = 5 resto 2
5 / 8 = indivisível portanto repita o primeiro número, resto 5
42 decimal = 52 octal
Verificando:
5 x 8¹ + 2 x 8⁰ = 40 + 2 = 42
Segue a mesma lógica do binário para decimal.

Decimal → Hexadecimal (Exemplo):
Obs: Hexadecimal se conta de 0 a F (16 algarismos), portanto:
0 - 1 - 2 - 3 - 4 - 5 - 6 - 7 - 8 - 9 - A - B - C - D - E - F
42 / 16 = 2 resto 10 (A)
2 / 16 = indivisível portanto repete o número, resto 2
42 decimal = 2A hexadecimal

Hexadecimal → Binário (Exemplo):
Obs: Cada hexadecimal é igual a 4 dígitos binários
2A → Binário
2 = 0010
A (10) = 1010
Agora somamos 0010 + 1010 = 00101010
Cortamos os zeros a esquerda portanto:
2A hexadecimal = 101010 binário

Octal → Binário (Exemplo):
52 → binário
5 = 101
2 = 010
Somamos os binários:
101 + 010 = 101010
52 octal = 101010 binário

Binário → Hexadecimal (Exemplos):
101010 → Hexadecimal:
101010 = 0010 1010
0010 = 2
1010 = A
101010 binário = 2A Hexadecimal

Binário → Octal (Exemplos):
101010 binário → octal
101 = 5
010 = 2
101010 binário = 52 Octal
              
Hexadecimal -> Decimal (Exemplos):
2A Hexadecimal -> Decimal
2 = 16x2 = 32
A = 10
32 + 10 = 42
2A Hexadecimal = 42 Decimal
              
Hexadecimal -> Octal (Exemplo):
2A Hexadecimal -> Octal
Nesse caso precisamos primeiro converter
pra decimal e depois para octal.
2A Hexadecimal = 42 Decimal
42 decimal = Octal
42 / 8 = 5 resto 2
5 / 8 = indivisível portanto repita o primeiro número, resto 5
42 decimal = 52 octal (inverte a ordem dos resultados)
              
Octal -> Decimal (Exemplos):
52 Octal -> Decimal
5x8 + 2x1 = 40+2 = 42
Obs: Cada casa do número multiplica por 8 com expoente
respectivo a casa partindo da direita pra esquerda
sendo a casa da "unidade" expoente 0, casa da "dezena" 
expoente 1, casa da "centena" expoente 2 e assim por diante.

Octal -> Hexadecimal (Exemplo):
Para fazermos essa conversão precisamos
converter octal pra binário
52 Octal -> Binário
5 = 101
2 = 010
101 + 010 = 101010
0010 = 2
1010 = A
2A Hexadecimal = 52 Octal
''')
        menu()
   
   
    elif opcao == "6":
        print('''
██████╗ ██████╗ ██████╗ ██╗ ██████╗  █████╗ ██████╗  ██████╗ 
██╔═══██╗██╔══██╗██╔══██╗██║██╔════╝ ██╔══██╗██╔══██╗██╔═══██╗
██║   ██║██████╔╝██████╔╝██║██║  ███╗███████║██║  ██║██║   ██║
██║   ██║██╔══██╗██╔══██╗██║██║   ██║██╔══██║██║  ██║██║   ██║
╚██████╔╝██████╔╝██║  ██║██║╚██████╔╝██║  ██║██████╔╝╚██████╔╝
 ╚═════╝ ╚═════╝ ╚═╝  ╚═╝╚═╝ ╚═════╝ ╚═╝  ╚═╝╚═════╝  ╚═════╝ 

     ██████╗  ██████╗ ██████╗     ██╗   ██╗████████╗██╗██╗     ██╗███████╗ █████╗ ██████╗ 
     ██╔══██╗██╔═══██╗██╔══██╗    ██║   ██║╚══██╔══╝██║██║     ██║╚══███╔╝██╔══██╗██╔══██╗
     ██████╔╝██║   ██║██████╔╝    ██║   ██║   ██║   ██║██║     ██║  ███╔╝ ███████║██████╔╝
     ██╔═══╝ ██║   ██║██╔══██╗    ██║   ██║   ██║   ██║██║     ██║ ███╔╝  ██╔══██║██╔══██╗
     ██║     ╚██████╔╝██║  ██║    ╚██████╔╝   ██║   ██║███████╗██║███████╗██║  ██║██║  ██║
     ╚═╝      ╚═════╝ ╚═╝  ╚═╝     ╚═════╝    ╚═╝   ╚═╝╚══════╝╚═╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝

         ███╗   ██╗ ██████╗ ███████╗███████╗ ██████╗     ██████╗ ██████╗  ██████╗  ██████╗ ██████╗  █████╗ ███╗   ███╗ █████╗ ██╗
         ████╗  ██║██╔═══██╗██╔════╝██╔════╝██╔═══██╗    ██╔══██╗██╔══██╗██╔═══██╗██╔════╝ ██╔══██╗██╔══██╗████╗ ████║██╔══██╗██║
         ██╔██╗ ██║██║   ██║███████╗███████╗██║   ██║    ██████╔╝██████╔╝██║   ██║██║  ███╗██████╔╝███████║██╔████╔██║███████║██║
         ██║╚██╗██║██║   ██║╚════██║╚════██║██║   ██║    ██╔═══╝ ██╔══██╗██║   ██║██║   ██║██╔══██╗██╔══██║██║╚██╔╝██║██╔══██║╚═╝
         ██║ ╚████║╚██████╔╝███████║███████║╚██████╔╝    ██║     ██║  ██║╚██████╔╝╚██████╔╝██║  ██║██║  ██║██║ ╚═╝ ██║██║  ██║██╗
         ╚═╝  ╚═══╝ ╚═════╝ ╚══════╝╚══════╝ ╚═════╝     ╚═╝     ╚═╝  ╚═╝ ╚═════╝  ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝╚═╝     ╚═╝╚═╝  ╚═╝╚═╝

                           ♥♥♥    ♥♥♥
                         ♥♥   ♥♥♥♥   ♥♥
                        ♥♥             ♥♥
                        ♥♥             ♥♥
                         ♥♥           ♥♥
                          ♥♥         ♥♥
                           ♥♥       ♥♥
                            ♥♥     ♥♥
                             ♥♥   ♥♥
                              ♥♥ ♥♥
                               ♥♥♥
                                ♥

════════════════════════════════════════════════════════════════════════════════════════
            TURMA 2º SEMESTRE DE CIÊNCIA DA COMPUTAÇÃO UNA DIVINÓPOLIS-MG 💖
════════════════════════════════════════════════════════════════════════════════════════''')
    else:
        print("Opção inválida, tente novamente!")
        menu()

menu()
