class celular():
    def __init__ (self,marca,modelo,preco):
        self.marca = marca
        self.modelo = modelo
        self.preco = preco
celular1 = celular ('motoroola', 'android' ,1.599)
celular2 = celular ('redmi','android',1.999)

print(celular1.marca)
print(celular1.modelo)
print(celular1.preco)
print('-----------------')
print(celular2.marca)
print(celular2.modelo)
print(celular2.preco)



