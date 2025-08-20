# funcoes.py

import subprocess

def run_command(cmd):
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        return result.stdout.strip()
    except subprocess.CalledProcessError:
        return None

def verificar_git_instalado():
    versao = run_command(["git", "--version"])
    if versao:
        print(f"Git Encontrado: {versao}")
        return True
    else:
        print("Git não encontrado!")
        return False

def obter_credenciais():
    usuario = run_command(["git", "config", "--global", "user.name"])
    email = run_command(["git", "config", "--global", "user.email"])
    return usuario, email

def configurar_git(usuario, email):
    run_command(["git", "config", "--global", "user.name", usuario])
    run_command(["git", "config", "--global", "user.email", email])
    print(f"Git configurado com:\nUsuário: {usuario}\nEmail: {email}")