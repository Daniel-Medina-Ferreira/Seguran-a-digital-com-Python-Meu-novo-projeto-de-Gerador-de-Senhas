import random
import string

def gerar_senha(tamanho):
    
    letras = string.ascii_letters  
    numeros = string.digits         
    simbolos = string.punctuation  


    todos_caracteres = letras + numeros + simbolos

    senha_lista = random.choices(todos_caracteres, k=tamanho)
    
    
    senha_final = "".join(senha_lista)
    
    return senha_final


print("--- GERADOR DE SENHAS SEGUROS ---")
try:
    qtd = int(input("Digite quantos caracteres você quer na senha: "))
    nova_senha = gerar_senha(qtd)
    print(f"\nSua senha gerada é: {nova_senha}")
    print("Guarde-a com segurança!")
except ValueError:
    print("Erro: Por favor, digite apenas números inteiros.")