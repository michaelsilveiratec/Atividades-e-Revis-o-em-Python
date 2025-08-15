#10. Faça um programa para motoristas do Uber que, ao inserir o CEP do endereço do
#destino do passageiro ele retorne qual região de São Paulo aquele CEP é. Utilize a
#documentação: https://viacep.com.br/
#Exemplo: ao inserir o CEP 02122-050 o resultado deve ser a mensagem: Bairro: Vila Maria
#Alta, Zona Norte de São Paulo.
#As zonas de São Paulo são: Norte, Sul, Leste, Oeste e Centro (indique também quando o
#destino da corrida é pra fora da grande são paulo, em cidades vizinhas). Esse programa
#será muito útil em relação à segurança dos motoristas, e com ele eles irão poder escolher
#pra qual destino querem ou não aceitar corridas.

import requests

def buscar_endereco(cep):
    cep_limpo = ''.join(filter(str.isdigit, cep))
    
    if len(cep_limpo) != 8:
        raise ValueError("CEP inválido")
    
    url = f"https://viacep.com.br/ws/{cep_limpo}/json/"
    response = requests.get(url)
    
    if response.status_code != 200:
        raise ConnectionError("Erro ao conectar à API do ViaCEP.")
    
    data = response.json()
    
    if "erro" in data:
        raise ValueError("CEP não encontrado.")
    
    return data

def determinar_zona(cep_str):
    cep_num = int(cep_str[:5])
    
    if 1000 <= cep_num <= 1599:
        return "Centro"
    elif 2000 <= cep_num <= 2999:
        return "Zona Norte"
    elif (3000 <= cep_num <= 3999) or (8000 <= cep_num <= 8499):
        return "Zona Leste"
    elif 4000 <= cep_num <= 4999:
        return "Zona Sul"
    elif 5000 <= cep_num <= 5999:
        return "Zona Oeste"
    else:
        return "Fora de São Paulo"

def identificar_zona_por_cep(cep):
    try:
        endereco = buscar_endereco(cep)
        bairro = endereco.get("bairro", "Bairro não informado")
        cidade = endereco.get("localidade", "")
        
        if cidade.lower() != "são paulo":
            return f"Bairro: {bairro}, cidade: {cidade} — Fora da capital."
        
        zona = determinar_zona(endereco["cep"].replace("-", ""))
        return f"Bairro: {bairro}, {zona} de São Paulo."
    
    except Exception as e:
        return f"Erro: {e}"

if __name__ == "__main__":
    cep_input = input("Digite o CEP do destino: ")
    resultado = identificar_zona_por_cep(cep_input)
    print(resultado)