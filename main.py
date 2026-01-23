import sqlite3
from tkinter import messagebox

class SistemaDeRegistro:
    def __init__(self):
        self.conn = sqlite3.connect('estudantes.db') # Db vem do inglês, significa banco de dados em português
        self.c = self.conn.cursor()
        self.create_table()

    def create_table(self):
        # language=sql
        self.c.execute('''CREATE TABLE IF NOT EXISTS estudantes (
                       id INTEGER PRIMARY KEY AUTOINCREMENT,
                       nome TEXT NOT NULL, 
                       email TEXT NOT NULL,
                       tel TEXT NOT NULL, 
                       sexo TEXT NOT NULL,
                       data_nascimento TEXT NOT NULL,
                       endereco TEXT NOT NULL,
                       curso TEXT NOT NULL,
                       picture TEXT NOT NULL)''')

    def register_stundent(self, estudantes):
        self.c.execute("INSERT INTO estudantes(nome, email, tel, sexo, data_nascimento, endereco, curso, picture) VALUES (?,?,?,?,?,?,?,?)", 
                       (estudantes))
        self.conn.commit()
        
        # Mostrnaod mensagem de confirmação
        messagebox.showinfo('Sucesso', 'Registro com sucesso!')
        
    def view_all_students(self):
        self.c.execute("SELECT * FROM estudantes")
        dados = self.c.fetchall()

        return dados
        
    def search_students(self, id):
        self.c.execute("SELECT * FROM estudantes WHERE id=?", (id,))
        dados = self.c.fetchone()

        return dados

    def update_student(self, novo_valores):
        query = "UPDATE estudantes SET nome=?, email=?, tel=?, sexo=?, data_nascimento=?, endereco=?, curso=?, picture=? WHERE id=?"
        self.c.execute(query, novo_valores)
        self.conn
        messagebox.showinfo('Sucesso', f'Estudante com ID{novo_valores[8]} foi atualizado.')


    def delete_student(self, id):
        self.c.execute("DELETE FROM estudantes WHERE id=?", (id,))
        self.conn.commit()
        messagebox.showinfo('Sucesso', f'Estudante com ID{id} foi deletado.')

# Criando uma instância de registro no sistema
sistema_de_registro = SistemaDeRegistro()

# estudante = ('Elena', 'elena@gmail.com', '5555', 'F', '01/05/2007', 'Angola, Luanda', 'Medicina', 'image2.png')
# sistema_de_registro.register_stundent(estudante)


# Ver todos os alunos
todos_alunos = sistema_de_registro.view_all_students()


# procurar alunos
# aluno_pesquisar = sistema_de_registro.search_students(3)

# atualizar aluno
# estudante = ('Elena', 'elena@gmail.com', '4444', 'F', '01/05/2007', 'Angola, Luanda', 'Medicina', 'image2.png', 2)
# aluno = sistema_de_registro.update_student(estudante)

# sistema_de_registro.delete_student(2)