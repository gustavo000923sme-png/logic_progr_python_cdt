'''
arquivos do tipo
txt -> arquivo em bloco de notas, textos simples;
csv -> arquivo em excel e google planilhas, texto simples, separados por virgula;
json -> arqyuvi en firnati de dicionário texto simples, separado por virgula;
'''



arquivo_read = open('arquivo_leitura.txt', 'r', encoding='utf-8')

conteudo_arquivo = arquivo_read.readline()

linhas = arquivo_read.readlines()

print(linhas[4].strip()) 
print(linhas[6].strip())

print(conteudo_arquivo)

arquivo_read.close 