# main.py

from funcoes import verificar_git_instalado, obter_credenciais, configurar_git

def main():
    GIT_USER = input("Digite seu usuário do GitHub: ")
    GIT_EMAIL = input("Digite seu email do GitHub: ")

    if not verificar_git_instalado():
        return

    usuario_atual, email_atual = obter_credenciais()

    if usuario_atual == GIT_USER and email_atual == GIT_EMAIL:
        print("O Git já está configurado corretamente.")
    else:
        print("O Git não está configurado com as credenciais desejadas.")
        print(f"Atual: {usuario_atual} / {email_atual}")
        print("Alterando credenciais...")
        configurar_git(GIT_USER, GIT_EMAIL)
        print("Configuração atualizada!")

if __name__ == "__main__":
    main()