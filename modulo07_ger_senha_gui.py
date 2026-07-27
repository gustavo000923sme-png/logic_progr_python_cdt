import random
import string
import tkinter as tk
from tkinter import messagebox

# --- PALETA DE CORES DEFINIDA ---
COR_AE = "#004d6e"  # Azul Escuro (Fundo principal)
COR_AM = "#0081ab"  # Azul Médio
COR_AC = "#00b1cd"  # Azul Claro (Bordas / Destaques)
COR_V  = "#a6c844"  # Verde (Botão principal)
COR_R  = "#b83764"  # Rosa/Vermelho
COR_A  = "#edce01"  # Amarelo (Texto de destaque)
COR_B  = "#4a3336"  # Escuro/Bordô (Texto do botão)

# --- LÓGICA DO GERADOR ---
def gerar_senha():
    try:
        tamanho = int(entry_tamanho.get())
        
        if tamanho <= 0:
            messagebox.showwarning("Atenção", "Por favor, digite um número maior que zero!")
            return

        senha_caracteres = string.ascii_letters + string.punctuation + string.digits
        senha_gerada = ''.join(random.choice(senha_caracteres) for _ in range(tamanho))
        
        messagebox.showinfo("Sua Senha", f"Sua senha criada foi:\n\n{senha_gerada}")

    except ValueError:
        messagebox.showerror("Erro", "Por favor, insira um número inteiro válido para o tamanho.")

# --- INTERFACE GRÁFICA (TKINTER) ---
janela = tk.Tk()
janela.title("Criar Senhas - Vocacao💙💛")
janela.geometry("400x325")
janela.resizable(False, False)
janela.configure(bg=COR_AE)  # Fundo da janela em Azul Escuro

# 1. Rótulo de instrução
label_instrucao = tk.Label(
    janela, 
    text="🔐 Criar Senhas - Vocacao v1 🔐", 
    font=("Arial", 12, "bold"),
    bg=COR_AE, 
    fg=COR_A  # Texto em Amarelo
)
label_instrucao.pack(pady=(25, 5))

# 2. Campo de entrada (Entry)
entry_tamanho = tk.Entry(
    janela, 
    font=("Arial", 12, "bold"), 
    justify="center",
    bg="white",
    fg=COR_B,
    relief="flat",
    highlightbackground=COR_AC,  # Borda em Azul Claro
    highlightcolor=COR_AC,
    highlightthickness=2
)
entry_tamanho.insert(0, "12")
entry_tamanho.pack(pady=10, ipady=3)

# 3. Botão para geramento
botao_gerar = tk.Button(
    janela, 
    text="GERAR SENHA", 
    command=gerar_senha, 
    bg=COR_V,                 # Fundo Verde
    fg=COR_B,                 # Texto em tom Escuro
    activebackground=COR_AC,   # Cor de fundo ao clicar (Azul Claro)
    activeforeground="white",
    font=("Arial", 10, "bold"),
    relief="flat",
    cursor="hand2"
)
botao_gerar.pack(pady=15, ipadx=10, ipady=4)

# 4. Loop principal
janela.mainloop()