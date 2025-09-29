import tkinter as tk
from tkinter import messagebox

# Função que verifica a nota
def verificar_nota():
    # Pega o texto da caixa de entrada
    nota_texto = entry_nota.get()
    
    # Substitui a vírgula por ponto, para aceitar notas decimais
    nota_texto = nota_texto.replace(",", ".")
    
    # Verifica se o texto é um número (incluindo números decimais)
    if nota_texto.replace(".", "", 1).isdigit():
        nota = float(nota_texto)
        
        # Define o resultado com base na nota
        if nota >= 7:
            resultado = "Aprovado!"
        elif nota >= 4:
            resultado = "Recuperação!!"
        else:
            resultado = "Reprovado!!"
        
        # Mostra o resultado em uma janela de mensagem
        messagebox.showinfo("Resultado", f"Situação: {resultado}")
    else:
        # Se o valor não for um número, mostra uma mensagem de erro
        messagebox.showerror("Erro", "Digite um número válido.")

# Cria a janela principal da interface
root = tk.Tk()
root.title("Verificador de Nota")
root.geometry("400x250")  # Define o tamanho da janela
root.config(bg="#f0f0f0") # Define a cor de fundo

# Cria um rótulo (label) com a instrução para o usuário
label_instrucao = tk.Label(root, text="Digite a nota do aluno:", bg="#f0f0f0", fg="black", font=("arial", 12, "bold"))
label_instrucao.pack(pady=10)

# Cria a caixa de entrada para digitar a nota
entry_nota = tk.Entry(root, width=20, font=("arial", 12))
entry_nota.pack(pady=5)

# Cria o botão "Verificar"
btn_verificar = tk.Button(root, text="Verificar", command=verificar_nota, bg="blue", fg="white", font=("arial", 12, "bold"))
btn_verificar.pack(pady=15)

# Inicia o loop principal da interface
root.mainloop()