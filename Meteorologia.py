from Funcoes import Funcoes as f
import pyautogui
import requests


def main():
    cidade = pyautogui.prompt("Digite o nome da cidade que deseja consultar o clima: ")
    country = pyautogui.prompt("Digite o código do país (ex: BR para Brasil, US para Estados Unidos): ")

    try:
        lugar = f.geocode(cidade, country)
        if not lugar:
            pyautogui.alert("Localização não encontrada. Tente novamente.")
            return

        temp, aparente = f.temperatura_atual(lugar["lat"], lugar["lon"])
        sensacao = f.classificar(temp)


        rotulo = lugar["nome"]
        if lugar.get("estado"):
            rotulo += f", {lugar['estado']},{lugar['pais']}"

        print(f"\nClima atual em {rotulo}:")
        if aparente is not None:
            pyautogui.alert(f"Clima  em {rotulo} \nTemperatura: {temp:.1f}°C (Sensação térmica: {aparente:.1f}°C)  \nAgora está {sensacao} ")
        else:
            pyautogui.alert(f"Temperatura: {temp:.1f}°C. \nAgora está {sensacao}")

    except requests.Timeout:
        pyautogui.alert("A requisição demorou muito para responder. Tente novamente mais tarde.")
    except requests.HTTPError as e:
        pyautogui.alert(f"Erro na requisição HTTP: {e}")
    except Exception as e:
        pyautogui.alert(f"Ocorreu um erro: {e}")


if __name__ == "__main__":
    main()
