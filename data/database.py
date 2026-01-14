import json
import os

ARQUIVO_DADOS = 'dados.json'

class BancoDados:
    def __init__(self):
        self.dados = self._carregar_dados()

    def _carregar_dados(self):
        if not os.path.exists(ARQUIVO_DADOS):
            return {"alunos": [], "disciplinas": [], "boletins": []}
        try:
            with open(ARQUIVO_DADOS, 'r', encoding='utf-8') as f:
                return json.load(f)
        except json.JSONDecodeError:
            return {"alunos": [], "disciplinas": [], "boletins": []}

    def salvar(self):
        with open(ARQUIVO_DADOS, 'w', encoding='utf-8') as f:
            json.dump(self.dados, f, indent=4, ensure_ascii=False)

    def _gerar_id(self, chave_lista):
        lista = self.dados[chave_lista]
        if not lista: return 1
        return max(item['id'] for item in lista) + 1

    # --- ALUNOS ---
    def adicionar_aluno(self, nome, nascimento):
        novo = {
            "id": self._gerar_id('alunos'),
            "nome": nome,
            "data_nascimento": nascimento
        }
        self.dados['alunos'].append(novo)
        self.salvar()

    def atualizar_aluno(self, id_aluno, nome, nascimento):
        for a in self.dados['alunos']:
            if a['id'] == id_aluno:
                a['nome'] = nome
                a['data_nascimento'] = nascimento
                self.salvar()
                return True
        return False

    def excluir_aluno(self, id_aluno):
        self.dados['alunos'] = [a for a in self.dados['alunos'] if a['id'] != id_aluno]
        self.dados['boletins'] = [b for b in self.dados['boletins'] if b['aluno_id'] != id_aluno]
        self.salvar()

    def get_alunos(self):
        return self.dados['alunos']

    # --- DISCIPLINAS (COM VALIDAÇÃO) ---
    def adicionar_disciplina(self, nome, codigo):
        # Verifica se código já existe
        if any(d['codigo'] == codigo for d in self.dados['disciplinas']):
            raise ValueError("Este código de disciplina já existe.")

        novo = {
            "id": self._gerar_id('disciplinas'),
            "nome": nome,
            "codigo": codigo
        }
        self.dados['disciplinas'].append(novo)
        self.salvar()

    def atualizar_disciplina(self, id_disc, nome, codigo):
        # Verifica duplicidade (ignorando a própria disciplina que está sendo editada)
        for d in self.dados['disciplinas']:
            if d['codigo'] == codigo and d['id'] != id_disc:
                raise ValueError("Este código de disciplina já está em uso por outra matéria.")

        for d in self.dados['disciplinas']:
            if d['id'] == id_disc:
                d['nome'] = nome
                d['codigo'] = codigo
                self.salvar()
                return True
        return False

    def excluir_disciplina(self, id_disc):
        self.dados['disciplinas'] = [d for d in self.dados['disciplinas'] if d['id'] != id_disc]
        self.dados['boletins'] = [b for b in self.dados['boletins'] if b['disciplina_id'] != id_disc]
        self.salvar()

    def get_disciplinas(self):
        return self.dados['disciplinas']

    # --- BOLETINS ---
    def registrar_nota(self, aluno_id, disc_id, n1, n2):
        media = (n1 + n2) / 2
        boletim = next((b for b in self.dados['boletins'] 
                        if b['aluno_id'] == aluno_id and b['disciplina_id'] == disc_id), None)
        
        if boletim:
            boletim['nota1'] = n1
            boletim['nota2'] = n2
            boletim['media'] = media
            msg = "atualizadas"
        else:
            self.dados['boletins'].append({
                "aluno_id": aluno_id,
                "disciplina_id": disc_id,
                "nota1": n1,
                "nota2": n2,
                "media": media
            })
            msg = "registradas"
        
        self.salvar()
        return msg

    def get_boletins_completos(self, filtro_aluno_id=None, filtro_disc_id=None):
        map_alunos = {a['id']: a['nome'] for a in self.dados['alunos']}
        map_discs = {d['id']: d['nome'] for d in self.dados['disciplinas']}
        
        relatorio = []
        for b in self.dados['boletins']:
            if filtro_aluno_id and b['aluno_id'] != filtro_aluno_id: continue
            if filtro_disc_id and b['disciplina_id'] != filtro_disc_id: continue

            relatorio.append({
                "aluno": map_alunos.get(b['aluno_id'], "---"),
                "disciplina": map_discs.get(b['disciplina_id'], "---"),
                "n1": b['nota1'],
                "n2": b['nota2'],
                "media": b['media'],
                "status": "APROVADO" if b['media'] >= 7.0 else "REPROVADO"
            })
        return relatorio