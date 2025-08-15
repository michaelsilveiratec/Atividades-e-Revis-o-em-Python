#8. Faça chamada à API restcountries, que retorna informações sobre países, extraia essas
#informações para as manipular conforme orientações abaixo. Por exemplo, ao acessar

#https://restcountries.com/v3.1/name/brazil, onde brazil é o país escolhido, é retor-
#nado em JSON vários dados sobre o Brasil, em posse disso você deve exibir no programa

#que criará:
#• Nome do país (Brasil), linguagem(s) (“Portuguese”...), região (“Americas”), subregião
#(“South America”) com a capital (“Brasilia”)
#• Sigla da moeda (BRL), nome (“Brazilian real”) e símbolo da moeda (“R$”)
#• Países que fazem fronteira com o Brasil: “ARG”, “BOL”, “COL”, “GUF”, “GUY” ...
#Permita que o usuário insira o nome do país (ex: italy, zambia, japan, canada, germany) e
#são retornados esses dados.

try:
    import requests
except ImportError:
    print("O pacote 'requests' não está instalado. Instale usando: pip install requests")
    exit(1)

def obter_dados_pais(nome_pais):
    url = f"https://restcountries.com/v3.1/name/{nome_pais}"
    try:
        resposta = requests.get(url)
        resposta.raise_for_status()
        dados = resposta.json()

        pais = dados[0]

        nome = pais["name"]["common"]
        linguas = ", ".join(pais.get("languages", {}).values())
        regiao = pais.get("region", "Desconhecida")
        subregiao = pais.get("subregion", "Desconhecida")
        capital = ", ".join(pais.get("capital", ["Desconhecida"]))
        moedas = pais.get("currencies", {})
        for codigo, info in moedas.items():
            sigla_moeda = codigo
            nome_moeda = info.get("name", "Desconhecida")
            simbolo_moeda = info.get("symbol", "N/A")
            break
        fronteiras = ", ".join(pais.get("borders", [])) if "borders" in pais else "Nenhum"

        print(f" Nome: {nome}")
        print(f" Línguas: {linguas}")
        print(f" Região: {regiao}, Sub-região: {subregiao}")
        print(f" Capital: {capital}")
        print(f" Moeda: {sigla_moeda} - {nome_moeda} ({simbolo_moeda})")
        print(f" Fronteiras: {fronteiras}")

    except requests.exceptions.RequestException as e:
        print(f"Erro ao acessar API: {e}")
    except (KeyError, IndexError) as e:
        print("Não foi possível encontrar as informações para o país informado.")

if __name__ == "__main__":
    pais_input = input("Digite o nome do país (em inglês, ex: brazil, italy, japan): ").strip().lower()
    obter_dados_pais(pais_input)