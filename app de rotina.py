import tkinter as tk
from tkinter import ttk

DIAS = ['SEGUNDA', 'TERÇA', 'QUARTA', 'QUINTA', 'SEXTA', 'SÁBADO', 'DOMINGO']

def main():
    app = Application()
    app.mainloop()

class Application(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Rotina Semanal com Treeview")
        self.geometry("1200x300")

        for i in range(7):
            self.columnconfigure(i, weight=1)
        self.rowconfigure(1, weight=1)

        
        for i, dia in enumerate(DIAS):
            lbl = ttk.Label(self, text=dia, anchor="center", font=("Helvetica", 10, "bold"))
            lbl.grid(row=0, column=i, padx=5, pady=2, sticky="nsew")

            frame = DiaDaSemana(self)
            frame.grid(row=1, column=i, padx=5, pady=2, sticky="nsew")

class DiaDaSemana(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)

        self.columnconfigure(0, weight=1)
        self.rowconfigure(1, weight=1)

       
        self.entry_hora = ttk.Entry(self, width=6)
        self.entry_hora.grid(row=0, column=0, padx=2, pady=2)

        self.entry_tarefa = ttk.Entry(self)
        self.entry_tarefa.grid(row=0, column=1, padx=2, pady=2)

        self.add_btn = ttk.Button(self, text="+", command=self.add_to_tree)
        self.add_btn.grid(row=0, column=2, padx=2)

        self.del_btn = ttk.Button(self, text="🗑", command=self.delete_selected)
        self.del_btn.grid(row=0, column=3, padx=2)

        
        self.tree = ttk.Treeview(self, columns=("hora", "tarefa"), show="headings", height=6)
        self.tree.heading("hora", text="Hora")
        self.tree.heading("tarefa", text="Tarefa")
        self.tree.column("hora", width=50, anchor="center")
        self.tree.column("tarefa", width=120, anchor="w")
        self.tree.grid(row=1, column=0, columnspan=4, sticky="nsew", pady=2)

        
        scrollbar = ttk.Scrollbar(self, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.grid(row=1, column=4, sticky="ns")

    def add_to_tree(self):
        hora = self.entry_hora.get().strip()
        tarefa = self.entry_tarefa.get().strip()
        if hora and tarefa:
            self.tree.insert("", tk.END, values=(hora, tarefa))
            self.entry_hora.delete(0, tk.END)
            self.entry_tarefa.delete(0, tk.END)

    def delete_selected(self):
        selected = self.tree.selection()
        for item in selected:
            self.tree.delete(item)

if __name__ == "__main__":
    main()