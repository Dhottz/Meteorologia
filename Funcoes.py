import requests


class Funcoes:

    def __init__(self):
        pass

    def geocode(cidade, country):

        nome = cidade 
        params = {
            "name": nome,
            "count": 1,
            "language": "pt",
            "format": "json",
            "country": country
        }
        r = requests.get("https://geocoding-api.open-meteo.com/v1/search", params=params, timeout=10)

        r.raise_for_status()
        data = r.json()
        resultados = data.get("results",[])
        if not resultados:
            raise ValueError("Localização não encontrada")
        res = resultados[0]
        return {
            "nome": res.get("name"),
            "lat": res["latitude"],
            "lon": res["longitude"],
            "estado": res.get("admin1"),
            "pais": res.get("country")
        }
    
    def temperatura_atual(lat, lon, timezone="auto"):
        params = {
            "latitude": lat,
            "longitude": lon,
            "current": "temperature_2m,apparent_temperature",
            "timezone": timezone
        }
        r = requests.get("https://api.open-meteo.com/v1/forecast", params=params, timeout=10)
        r.raise_for_status()
        data = r.json()
        current = data.get("current",{})
        temp = current.get("temperature_2m")
        aparente = current.get("apparent_temperature")
        if temp is None:
            raise ValueError("Não foi possível obter o clima atual")
        return float(temp), float(aparente) if aparente is not None else None
    

    def classificar(temp):
        if temp < 0:
            return "Extremo Frio"
        elif 0 <= temp < 15:
            return "Frio"
        elif 15 <= temp < 25:
            return "Agradável"
        elif 25 <= temp < 35:
            return "Quente"
        else:
            return "Extremo Calor"