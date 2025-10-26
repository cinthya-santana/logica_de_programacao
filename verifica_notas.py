import tkinter as tk
from tkinter import messagebox
def verificar_aprovacao():
    try:
        notas = []
        for i in range(3):
            nota = float(entry_notas[i].get())
            if nota < 0 or nota > 10:
                messagebox.showerror("Erro", "As notas devem estar entre 0 e 10.")
                return
            notas.append(nota)
        
        media = sum(notas) / len(notas)

        if media >= 7:
            resultado = f"Média: {media:.2f}\nSituação: Aprovado ✅"
        elif media >= 5:
            resultado = f"Média: {media:.2f}\nSituação: Recuperação ⚠️"
        else:
            resultado = f"Média: {media:.2f}\nSituação: Reprovado ❌"
                messagebox.showinfo("Resultado", resultado)
        except ValueError:
        messagebox.showerror("Erro", "Digite apenas números válidos.")

# Criando a janela principal
janela = tk.Tk()
janela.title("Verificador de Notas")
janela.geometry("300x250")

label_titulo = tk.Label(janela, text="Verificação de Notas", font=("Arial", 14, "bold"))
label_titulo.pack(pady=10)

entry_notas = []
for i in range(3):
    label = tk.Label(janela, text=f"Nota {i+1}:")
    label.pack()
    entry = tk.Entry(janela)
    entry.pack()
    entry_notas.append(entry)
btn_verificar = tk.Button(janela, text="Verificar Situação", command=verificar_aprovacao)
btn_verificar.pack(pady=15)
janela.mainloop()