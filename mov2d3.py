
def mov2D4():

fig ,grafico = ptl.subplots(1,2 ,figsize=(12,5))

grafico[0].plot(df["tempo (s)"], df["deslocamento (m)"],color ="black")
grafico[0].set_title("Deslocamento x Tempo")
grafico[0].set_xlabel("Tempo (s)")
grafico[0].set_ylabel("deslocamento (m)")

grafico[1].plot(df["tempo (s)"], df["altura (m)"],color = "red")
grafico[1].set_title("altura x Tempo")
grafico[0].set_xlabel("Tempo (s)")
grafico[0].set_ylabel("altura (m)")



