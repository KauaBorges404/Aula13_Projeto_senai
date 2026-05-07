from tkinter import *
from tkinter import messagebox

cliente = Tk()
cliente.title("Solicitar senha")
cliente.geometry=("300x250")
cliente.configure(bg="midnight blue")

contador = 1
fila = []
senha_atual = StringVar()
senha_atual.set("---")

admin = Toplevel(cliente)
admin.title("administrador")
admin.geometry("300x350")
admin.configure(bg="dodger blue")

Label(admin, text="Fila de senhas", font=("Arial", 14)).pack(pady=10)

lista_admin = Listbox(admin, width=20, height=10)
lista_admin.pack(pady=10)

painel = Toplevel(cliente)
painel.title("Painel de Senhas")
painel.geometry("400x300")
painel.configure(bg="blue")

Label(painel, text="Senha Atual", font=("Arial, 20")).pack(pady=20)

Label(
    painel,
    textvariable=senha_atual,
    font=("Arial", 40),
    fg="blue"
).pack(pady=20)


cliente.mainloop()