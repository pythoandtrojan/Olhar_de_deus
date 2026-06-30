from src.cpf import SisregConsulta
from colorama import init, Fore, Style, Back
import pyfiglet
import os

# Inicializa o colorama
init(autoreset=True)

def limpar_tela():
    """Limpa a tela do terminal"""
    os.system('cls' if os.name == 'nt' else 'clear')

def banner():
    """Exibe um banner estilizado"""
    limpar_tela()
    
    # Cria o banner com pyfiglet
    banner_texto = pyfiglet.figlet_format("SISREG", font="slant")
    
    print(Fore.CYAN + "=" * 80)
    print(Fore.MAGENTA + banner_texto)
    print(Fore.YELLOW + " " * 25 + "🔍 CONSULTA CPF - SISTEMA ÚNICO DE SAÚDE")
    print(Fore.CYAN + "=" * 80)
    print(Fore.GREEN + "📌 Desenvolvido para consultas no Sistema de Regulação")
    print(Fore.WHITE + "🔒 Dados protegidos - Uso autorizado apenas para fins legítimos")
    print(Fore.CYAN + "-" * 80 + "\n")

def menu():
    """Menu principal do sistema"""
    while True:
        banner()
        
        print(Fore.YELLOW + "[1]" + Fore.WHITE + " 🔍 Consultar CPF")
        print(Fore.RED + "[0]" + Fore.WHITE + " 🚪 Sair do sistema")
        print(Fore.CYAN + "-" * 80)
        
        try:
            escolha = int(input(Fore.GREEN + "📝 Escolha uma opção > > " + Fore.WHITE))
            
            if escolha == 1:
                consultar_cpf()
            elif escolha == 0:
                print(Fore.YELLOW + "\n👋 Saindo do sistema...")
                print(Fore.GREEN + "✅ Até logo!")
                break
            else:
                print(Fore.RED + "❌ Opção inválida! Tente novamente.")
                input(Fore.CYAN + "\n⏎ Pressione ENTER para continuar...")
                
        except ValueError:
            print(Fore.RED + "❌ Erro: Digite apenas números!")
            input(Fore.CYAN + "\n⏎ Pressione ENTER para continuar...")

def consultar_cpf():
    """Função para consultar CPF"""
    banner()
    print(Fore.YELLOW + "🔍 CONSULTA CPF")
    print(Fore.CYAN + "-" * 80)
    
    while True:
        try:
            cpf_input = input(Fore.GREEN + "📝 Digite o CPF (apenas números): " + Fore.WHITE)
            
            # Remove espaços e caracteres especiais
            cpf_input = ''.join(filter(str.isdigit, cpf_input))
            
            if len(cpf_input) != 11:
                print(Fore.RED + "❌ CPF inválido! Deve conter 11 dígitos.")
                continue
                
            cpf = int(cpf_input)
            
            print(Fore.CYAN + "\n🔄 Processando consulta..." + Fore.YELLOW)
            
            # Realiza a consulta
            resultado = SisregConsulta(cpf)
            
            # Exibe o resultado com estilo
            print(Fore.GREEN + "\n✅ CONSULTA REALIZADA COM SUCESSO!")
            print(Fore.CYAN + "-" * 80)
            print(Fore.WHITE + str(resultado))
            print(Fore.CYAN + "-" * 80)
            
            break
            
        except ValueError:
            print(Fore.RED + "❌ Erro: Digite apenas números!")
            continue
        except Exception as e:
            print(Fore.RED + f"❌ Erro ao consultar: {str(e)}")
            break
    
    input(Fore.CYAN + "\n⏎ Pressione ENTER para voltar ao menu...")

if __name__ == "__main__":
    try:
        menu()
    except KeyboardInterrupt:
        print(Fore.YELLOW + "\n\n👋 Programa interrompido pelo usuário.")
        print(Fore.GREEN + "✅ Até logo!")
    except Exception as e:
        print(Fore.RED + f"\n❌ Erro inesperado: {str(e)}")
