import sqlite3

# Define o caminho para o banco de dados.
db_path = 'db.sqlite3'

def create_connection(db_file):
    """Cria uma conexão com o banco de dados SQLite."""
    conn = None
    try:
        conn = sqlite3.connect(db_file)
        return conn
    except sqlite3.Error as e:
        print(f"Erro ao conectar ao banco de dados: {e}")
    return conn

def create_livro(conn, livro):
    """Cria um novo livro na tabela livros_livro."""
    sql = ''' INSERT INTO livros_livro(titulo, autor, ano_publicacao, disponivel)
              VALUES(?,?,?,?) '''
    cur = conn.cursor()
    cur.execute(sql, livro)
    conn.commit()
    return cur.lastrowid

def select_all_livros(conn):
    """Consulta todos os livros da tabela livros_livro."""
    cur = conn.cursor()
    cur.execute("SELECT * FROM livros_livro")
    rows = cur.fetchall()
    return rows

def main():
    conn = create_connection(db_path)
    if conn:
        print("Conexão com o banco de dados SQLite bem-sucedida.")

        # Lista de 50 livros para adicionar
        livros_para_adicionar = [
            ("1984", "George Orwell", 1949, True),
            ("O Senhor dos Anéis", "J.R.R. Tolkien", 1954, True),
            ("O Pequeno Príncipe", "Antoine de Saint-Exupéry", 1943, True),
            ("Dom Quixote", "Miguel de Cervantes", 1605, True),
            ("Cem Anos de Solidão", "Gabriel García Márquez", 1967, True),
            ("Harry Potter e a Pedra Filosofal", "J.K. Rowling", 1997, True),
            ("A Revolução dos Bichos", "George Orwell", 1945, True),
            ("Crime e Castigo", "Fiódor Dostoiévski", 1866, True),
            ("O Alquimista", "Paulo Coelho", 1988, True),
            ("Orgulho e Preconceito", "Jane Austen", 1813, True),
            ("O Guia do Mochileiro das Galáxias", "Douglas Adams", 1979, True),
            ("O Sol é para Todos", "Harper Lee", 1960, True),
            ("Fahrenheit 451", "Ray Bradbury", 1953, True),
            ("Moby Dick", "Herman Melville", 1851, True),
            ("O Morro dos Ventos Uivantes", "Emily Brontë", 1847, True),
            ("A Divina Comédia", "Dante Alighieri", 1320, True),
            ("Guerra e Paz", "Liev Tolstói", 1869, True),
            ("Ulisses", "James Joyce", 1922, True),
            ("O Hobbit", "J.R.R. Tolkien", 1937, True),
            ("Memórias Póstumas de Brás Cubas", "Machado de Assis", 1881, True),
            ("Ensaio sobre a Cegueira", "José Saramago", 1995, True),
            ("A Metamorfose", "Franz Kafka", 1915, True),
            ("O Apanhador no Campo de Centeio", "J.D. Salinger", 1951, True),
            ("O Retrato de Dorian Gray", "Oscar Wilde", 1890, True),
            ("O Estrangeiro", "Albert Camus", 1942, True),
            ("As Crônicas de Nárnia", "C.S. Lewis", 1950, True),
            ("Admirável Mundo Novo", "Aldous Huxley", 1932, True),
            ("Frankenstein", "Mary Shelley", 1818, True),
            ("Vinte Mil Léguas Submarinas", "Júlio Verne", 1870, True),
            ("A Ilha do Tesouro", "Robert Louis Stevenson", 1883, True),
            ("Viagem ao Centro da Terra", "Júlio Verne", 1864, True),
            ("O Código Da Vinci", "Dan Brown", 2003, True),
            ("E o Vento Levou", "Margaret Mitchell", 1936, True),
            ("A Menina que Roubava Livros", "Markus Zusak", 2005, True),
            ("A Garota do Lago", "Rachel Caine", 2017, True),
            ("O Nome do Vento", "Patrick Rothfuss", 2007, True),
            ("O Leão, a Feiticeira e o Guarda-Roupa", "C.S. Lewis", 1950, True),
            ("O Silêncio dos Inocentes", "Thomas Harris", 1988, True),
            ("O Diário de Anne Frank", "Anne Frank", 1947, True),
            ("A Sombra do Vento", "Carlos Ruiz Zafón", 2001, True),
            ("A Dama das Camélias", "Alexandre Dumas Filho", 1848, True),
            ("O Conde de Monte Cristo", "Alexandre Dumas", 1844, True),
            ("O Processo", "Franz Kafka", 1925, True),
            ("A Sangue Frio", "Truman Capote", 1966, True),
            ("O Pequeno Nicolau", "René Goscinny", 1959, True),
            ("A Felicidade Põe Fim à História", "Jonathan Franzen", 2001, True),
            ("A Estrada", "Cormac McCarthy", 2006, True),
            ("Cidades de Papel", "John Green", 2008, True),
            ("A Culpa é das Estrelas", "John Green", 2012, True),
            ("Kafka à Beira-Mar", "Haruki Murakami", 2002, True)
        ]
        
        # Limpa o banco antes de adicionar os novos dados
        conn.execute("DELETE FROM livros_livro")
        conn.commit()
        
        # Adicionar todos os livros da lista
        print("\n--- Adicionando 50 livros ---")
        for livro in livros_para_adicionar:
            create_livro(conn, livro)
        print("Todos os 50 livros foram adicionados.")

        # Listar todos os livros para ver se foram adicionados
        print("\n--- Listando todos os livros ---")
        livros = select_all_livros(conn)
        for livro in livros:
            print(livro)

        conn.close()
        print("\nConexão com o banco de dados fechada.")

if __name__ == '__main__':
    main()