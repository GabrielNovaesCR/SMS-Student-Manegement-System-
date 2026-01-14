import tkinter as tk
from tkinter import ttk
from data.database import BancoDados
from ui import AbaAlunos, AbaDisciplinas, AbaNotas, AbaRelatorio

class SistemaApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestão Acadêmica Pro")
        self.root.geometry("900x650") # Um pouco maior para acomodar o novo layout

        self._configurar_estilo_visual()

        self.db = BancoDados()

        # Criação do Notebook (Abas)
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(expand=True, fill='both', padx=10, pady=10)

        # Instancia as Views
        self.aba_alunos = AbaAlunos(self.notebook, self.db)
        self.aba_disc = AbaDisciplinas(self.notebook, self.db)
        self.aba_notas = AbaNotas(self.notebook, self.db)
        self.aba_rel = AbaRelatorio(self.notebook, self.db)

        # Adiciona ao notebook com ícones (simulados por texto/espaço)
        self.notebook.add(self.aba_alunos, text='  Alunos  ')
        self.notebook.add(self.aba_disc, text='  Disciplinas  ')
        self.notebook.add(self.aba_notas, text='  Notas  ')
        self.notebook.add(self.aba_rel, text='  Relatórios  ')

        self.notebook.bind("<<NotebookTabChanged>>", self.ao_mudar_aba)
        
        # Carregamento inicial
        self.aba_alunos.atualizar()
        self.aba_disc.atualizar()

    def _configurar_estilo_visual(self):
        # Paleta de Cores (Estilo "Modern Dark")
        cor_fundo = "#2b2b2b"       # Cinza escuro suave
        cor_texto = "#ffffff"       # Branco
        cor_entry = "#3c3c3c"       # Cinza um pouco mais claro para inputs
        cor_destaque = "#007acc"    # Azul vibrante (tipo VS Code)
        cor_destaque_hover = "#005f9e"
        
        style = ttk.Style()
        style.theme_use('clam') # 'clam' permite maior customização de cores

        # Configuração Geral
        style.configure(".", 
                        background=cor_fundo, 
                        foreground=cor_texto, 
                        font=("Segoe UI", 10)) # Fonte mais moderna e legível
        
        # Labels e Frames
        style.configure("TLabel", background=cor_fundo, foreground=cor_texto)
        style.configure("TFrame", background=cor_fundo)
        style.configure("TLabelframe", background=cor_fundo, foreground=cor_destaque, bordercolor="#444")
        style.configure("TLabelframe.Label", background=cor_fundo, foreground=cor_destaque, font=("Segoe UI", 10, "bold"))

        # Botões
        style.configure("TButton", 
                        background="#3e3e42", 
                        foreground="white", 
                        borderwidth=0, 
                        padding=6,
                        font=("Segoe UI", 9, "bold"))
        style.map("TButton", 
                  background=[('active', cor_destaque), ('pressed', cor_destaque_hover)],
                  foreground=[('active', 'white')])

        # Entradas de Texto (Entry)
        style.configure("TEntry", 
                        fieldbackground=cor_entry, 
                        foreground="white", 
                        padding=5,
                        insertcolor="white", # Cor do cursor
                        borderwidth=0)
        
        # Combobox
        style.configure("TCombobox", 
                        fieldbackground=cor_entry, 
                        background=cor_fundo, 
                        foreground="white", 
                        arrowcolor="white",
                        padding=5)

        # Tabelas (Treeview) - Onde a mágica acontece
        style.configure("Treeview", 
                        background="#252526", 
                        fieldbackground="#252526", 
                        foreground="#e0e0e0", 
                        rowheight=30, # Aumenta a altura da linha para ficar elegante
                        borderwidth=0)
        
        style.configure("Treeview.Heading", 
                        background="#333333", 
                        foreground="white", 
                        font=("Segoe UI", 10, "bold"),
                        relief="flat",
                        padding=5)
        
        style.map("Treeview", 
                  background=[('selected', cor_destaque)], 
                  foreground=[('selected', 'white')])

        # Configura a janela raiz
        self.root.configure(bg=cor_fundo)

    def ao_mudar_aba(self, event):
        aba_selecionada = self.notebook.select()
        widget = self.notebook.nametowidget(aba_selecionada)
        if hasattr(widget, 'atualizar'):
            widget.atualizar()

if __name__ == "__main__":
    root = tk.Tk()
    app = SistemaApp(root)
    root.mainloop()