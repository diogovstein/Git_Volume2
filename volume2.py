#variáveis
larg=0.0
alt=0.0
prof=0.0
per=0.0
Vol=0.0
#entrada sistema
larg=float(input("Largura"))
alt=float(input("Altura"))
prof=float(input("Profundidade"))
#Processamento
Vol=larg*alt*prof#saída
per=(larg*2)+(alt*2)
print(f"Volume: {Vol} cm³")
print(f"Perímetro total da caixa: {per}cm")