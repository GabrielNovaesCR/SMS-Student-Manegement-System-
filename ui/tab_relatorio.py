import tkinter as tk
from tkinter import ttk
from .base import BaseTab

class AbaRelatorio(BaseTab):
    def setup_ui(self):
        # --- PAINEL DE FILTROS ---
        frame_filtro = ttk.LabelFrame(self, text="Opções de Visualização")
        frame_filtro.pack(fill="x", padx=10, pady=5)

        self.var_tipo_relatorio = tk.StringVar(value="geral")
        
        # Radio buttons
        rb1 = ttk.Radiobutton(frame_filtro, text="Geral (Turma)", variable=self.var_tipo_relatorio, 
                              value="geral", command=self.ao_mudar_tipo_filtro)
        rb2 = ttk.Radiobutton(frame_filtro, text="Por Aluno", variable=self.var_tipo_relatorio, 
                              value="aluno", command=self.ao_mudar_tipo_filtro)
        rb3 = ttk.Radiobutton(frame_filtro, text="Por Disciplina", variable=self.var_tipo_relatorio, 
                              value="disc", command=self.ao_mudar_tipo_filtro)
        
        rb1.pack(side="left", padx=10)
        rb2.pack(side="left", padx=10)
        rb3.pack(side="left", padx=10)

        # Combobox dinâmico (fica desativado no modo Geral)
        self.combo_filtro = ttk.Combobox(frame_filtro, state="disabled", width=30)
        self.combo_filtro.pack(side="left", padx=10)
        self.combo_filtro.bind("<<ComboboxSelected>>", self.atualizar_tabela)

        # --- LABEL DE MÉDIA ---
        self.lbl_geral = ttk.Label(self, text="Média Geral: --", font=("Arial", 12, "bold"))
        self.lbl_geral.pack(pady=5)

        # --- TABELA ---
        cols = ('aluno', 'disc', 'n1', 'n2', 'media', 'status')
        self.tree = ttk.Treeview(self, columns=cols, show='headings')
        self.tree.heading('aluno', text='Aluno')
        self.tree.heading('disc', text='Disciplina')
        self.tree.heading('n1', text='N1'); self.tree.column('n1', width=50)
        self.tree.heading('n2', text='N2'); self.tree.column('n2', width=50)
        self.tree.heading('media', text='Média'); self.tree.column('media', width=60)
        self.tree.heading('status', text='Status')
        
        self.tree.tag_configure('aprovado', foreground='#00ff00')
        self.tree.tag_configure('reprovado', foreground='#ff5555')
        self.tree.pack(fill="both", expand=True, padx=10, pady=5)

    def ao_mudar_tipo_filtro(self):
        tipo = self.var_tipo_relatorio.get()
        self.combo_filtro.set('') # Limpa seleção anterior
        
        if tipo == 'geral':
            self.combo_filtro.config(state='disabled', values=[])
            self.atualizar_tabela()
        
        elif tipo == 'aluno':
            self.combo_filtro.config(state='readonly')
            alunos = self.db.get_alunos()
            self.combo_filtro['values'] = [f"{a['id']} - {a['nome']}" for a in alunos]
            if alunos: self.combo_filtro.current(0); self.atualizar_tabela()
            
        elif tipo == 'disc':
            self.combo_filtro.config(state='readonly')
            discs = self.db.get_disciplinas()
            self.combo_filtro['values'] = [f"{d['id']} - {d['nome']}" for d in discs]
            if discs: self.combo_filtro.current(0); self.atualizar_tabela()

    def atualizar(self):
        # Este método é chamado automaticamente ao clicar na aba
        # Mantemos o estado atual do filtro, apenas recarregamos os dados se necessário
        self.ao_mudar_tipo_filtro()

    def atualizar_tabela(self, event=None):
        # Limpa tabela
        for i in self.tree.get_children(): self.tree.delete(i)
        
        tipo = self.var_tipo_relatorio.get()
        filtro_aluno = None
        filtro_disc = None

        # Define IDs de filtragem com base na Combobox
        if self.combo_filtro.get():
            try:
                id_selecionado = int(self.combo_filtro.get().split(' - ')[0])
                if tipo == 'aluno':
                    filtro_aluno = id_selecionado
                elif tipo == 'disc':
                    filtro_disc = id_selecionado
            except:
                pass # Caso erro no parse, mantém sem filtro

        # Busca dados filtrados no Model
        dados = self.db.get_boletins_completos(filtro_aluno_id=filtro_aluno, filtro_disc_id=filtro_disc)
        
        soma = 0
        for item in dados:
            tag = 'aprovado' if item['status'] == 'APROVADO' else 'reprovado'
            self.tree.insert('', tk.END, values=(
                item['aluno'], item['disciplina'], item['n1'], item['n2'], 
                f"{item['media']:.2f}", item['status']
            ), tags=(tag,))
            soma += item['media']
            
        rotulo_media = "Média "
        if tipo == 'geral': rotulo_media += "Geral da Turma"
        elif tipo == 'aluno': rotulo_media += "do Aluno"
        elif tipo == 'disc': rotulo_media += "da Disciplina"

        if dados:
            self.lbl_geral.config(text=f"{rotulo_media}: {soma/len(dados):.2f}")
        else:
            self.lbl_geral.config(text=f"{rotulo_media}: --")