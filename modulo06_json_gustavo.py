'''
Javascript object notation (JSON)
é um formato leve de troca de dados,
fácil para humanos lerem e escreverem,
e fácil para máquinas analisarem e 
gerarem. Ele é baseado em um subconjunto
da linguagem de programação Javascript,
mas independente de linguaem com muitos
diomas de programação incluindo o código 
para gerar e analisar JSON
'''



import json



with open('arquivo_leitura_em_json_gustavo.json','r') as arquivo:
    dados_arquvio = json.load(arquivo)



    dados_formatados = []



for item in dados_arquvio:

    aluno_formatado = {
    "Nome completo": item.get("nome") or item.get("Nome completo"),
    "idade": item.get("idade"),
    "CEP": item.get("RestMatr") or item.get("ResgMatr"),
    "E-Mail": item.get("email") or item.get("E-mail")
    }
    dados_formatados.append(aluno_formatado)



    with open('alunos_indicadores.json', 'w', encoding='utf-8') as novo_arquivo:
        json.dump(dados_formatados,ensure_ascil=False, indent=2)

    print("Novo arquivo 'alunos_indicadores.json' criado com sucesso!")    