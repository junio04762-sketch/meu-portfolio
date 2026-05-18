import webbrowser
import os
import time
import pyautogui

def modo_jarvis():
    print("Iniciando Modo Programador, Senhor...")
    
    # 1. Abrir os sites de estudo e entretenimento
    # Você pode trocar os links por outros que use mais
    webbrowser.open("https://www.youtube.com")
    webbrowser.open("https://www.google.com")
    
    # 2. Abrir o Spotify (se estiver instalado no Windows)
    os.system("start spotify")
    
    # Pequena pausa para carregar o navegador
    time.sleep(2)
    
    # 3. Abrir o seu editor de Java
    # Se você usa o VS Code, o comando geralmente é 'code'
    # Se usa outro, podemos ajustar o caminho
    os.system("start code") 

    print("Tudo pronto! Bom trabalho.")

# Executa o comando
modo_jarvis()