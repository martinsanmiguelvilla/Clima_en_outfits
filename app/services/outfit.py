def get_outfit_recommendation(weather: dict):
    temperature = weather.get("temperature", 0)
    feels_like = weather.get("feels_like", temperature)
    humidity = weather.get("humidity", 0)
    cloudiness = weather.get("cloudiness", 0)
    wind_speed = weather.get("wind_speed", 0)
    max_uv_index = weather.get("max_uv_index", None)
    pop = weather.get("pop", 0)

    outfit = []
    extras = []

    reference_temp = feels_like

    if reference_temp < 10:
        outfit.append("abrigo")
        outfit.append("buzo o sweater")
        outfit.append("pantalón largo")
    elif reference_temp < 18:
        outfit.append("campera liviana")
        outfit.append("remera")
        outfit.append("pantalón largo")
    elif reference_temp < 25:
        outfit.append("remera")
        outfit.append("pantalón cómodo")
    else:
        outfit.append("ropa liviana")
        outfit.append("remera de manga corta")
        outfit.append("short o ropa fresca")

    if wind_speed >= 8:
        extras.append("llevar una campera por el viento")

    if pop >= 0.4:
        extras.append("hay chances de lluvia, mejor llevar paraguas")

    if humidity >= 80 and reference_temp >= 24:
        extras.append("puede sentirse pesado o pegajoso")

    if cloudiness >= 85:
        extras.append("el cielo va a estar muy nublado")

    if max_uv_index is not None and max_uv_index >= 6:
        extras.append("usar protector solar")

    return {
        "recommended_outfit": outfit,
        "extras": extras
    }