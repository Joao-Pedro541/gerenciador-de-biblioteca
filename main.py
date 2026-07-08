import time


class library:
    def __init__(self):
        self.commands = {
            "adicionar": self.addBooks,
            "listar": self.listBooks,
            "remover": self.removeBooks,
            "atualizar quantidade": self.updateBooks,
            "registrar empréstimo": self.recordLoan,
            "exibir histórico de empréstimos": self.showLoan,
            "sair": self.exit,
        }

        self.inExecution = True

        self.Books = {}

    def addBooks(self):
        name = input("qual o nome do livro? ").lower()
        
        

        if name in self.Books:
            print("\nesse livro já existe no sistema\n")
            return
        
        author = input("qual o nome do autor? ").lower()
        
        try:
            quant = int(input("qual a quantidade? "))
        except ValueError:
            print("\nadicione um número válido\n")
            return
        self.Books[name] = {"author": author, "quantidade": quant, "emprestimo": 0}
        print(f"\no livro {name} do autor:{author}, foi adicionado no sistema")

    def listBooks(self):
        print(f"\nlivros no sistema:\n" + "\n".join(f"{book} \n    author: {self.Books[book]['author']}\n    quantidade: {self.Books[book]['quantidade']}" for book in self.Books))

    def removeBooks(self):
        name = input("qual o nome do livro? ").lower()
        
        if name not in self.Books:
            print("\nesse livro não existe no sistema\n")
            return
        del self.Books[name]

    def updateBooks(self):
        name = input("\nqual o nome do livro? ").lower()
        
        if name not in self.Books:
            print("\nesse livro não existe no sistema\n")
            return
        
        try:
            quant = int(input("qual a quantidade? "))
        except ValueError:
            print("adicione um número válido")
            return
        
        if quant <= 0:
            print("\ncoloque maior que zero\n")
            return
        

        self.Books[name]["quantidade"] = quant
        print(f"\nlivro {name} atualizado para {quant}\n")

    def recordLoan(self):
        name = input("\nqual o nome do livro? ").lower()
        
        if name not in self.Books:
            print("\nesse livro não existe no sistema\n")
            return
        
        try:
            quant = int(input("qual a quantidade? "))
        except ValueError:
            print("adicione um número válido")
            return

        if quant > self.Books[name]["quantidade"] or quant <= 0:
                print(f"\ncoloque uma quantidade maior que zero e menor que {self.Books[name]['quantidade']}\n")
                return
            
        self.Books[name]["emprestimo"] = quant

    def showLoan(self):
        print("livros emprestados: \n" + "\n".join(f"{book} \n    author: {self.Books[book]['author']}\n    quantidade emprestada: {self.Books[book]['emprestimo']}" for book in self.Books if self.Books[book]["emprestimo"] > 0))

    def exit(self):
        self.inExecution = False
        return False

    def localizateCommand(self,command):
        
        for c in self.commands.keys():
            quantAccept = 0
            quantMax = len(c) + 1
            for cm in range(min(len(c), len(command))):
                if c[cm] == command[cm]:
                    quantAccept += 1
            if quantAccept/quantMax >= 0.5:
                time.sleep(1)
                respota = input(f"por acaso está tentando executar o commando {c}?(y/n) ").lower()
                if respota == "y":
                    self.commands[c]()
                    return
                        
        print("\ncomando não encontrado\n")

    def start(self):
        while self.inExecution:
            time.sleep(2)
            print("segue a lista de comandos:\n" +"\n".join(c for c in self.commands))
            command = input("\nqual comando executar? ").lower()

            try:
                self.commands[command]()
            except KeyError:
                self.localizateCommand(command)



if __name__ == "__main__":
    biblioteca = library()
    biblioteca.start()
