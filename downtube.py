from pytubefix import YouTube
from pytubefix.cli import on_progress
from pathlib import Path
import sys

def baixar_youtube(url, destino="downloads", apenas_audio=False):
    try:
        # Cria a pasta de destino
        destino = Path(destino)
        destino.mkdir(exist_ok=True)

        # Cria o objeto YouTube
        yt = YouTube(url, on_progress_callback=on_progress)

        # Mostra informações do vídeo
        print("\n=== Informações do Vídeo ===")
        print(f"Título: {yt.title}")
        print(f"Autor: {yt.author}")
        print(f"Duração: {yt.length // 60} min {yt.length % 60} s")
        print(f"Views: {yt.views:,}")
        print(f"Publicado em: {yt.publish_date}\n")

        # Se quiser apenas o áudio
        if apenas_audio:
            print("➡ Baixando apenas o áudio (formato MP4, pode converter para MP3 depois)...")
            stream = yt.streams.filter(only_audio=True).first()
            out_file = stream.download(output_path=destino)
            print(f"✅ Áudio salvo em: {out_file}")

        else:
            print("➡ Baixando vídeo em alta resolução...")
            stream = yt.streams.get_highest_resolution()
            out_file = stream.download(output_path=destino)
            print(f"✅ Vídeo salvo em: {out_file}")

    except Exception as e:
        print(f"❌ Erro ao tentar baixar: {e}")

if __name__ == "__main__":
    # Se quiser passar a URL direto na execução: python script.py <URL>
    if len(sys.argv) > 1:
        url = sys.argv[1]
    else:
        url = input("Digite a URL do vídeo: ")

    opcao = input("Baixar apenas o áudio? (s/n): ").strip().lower()
    apenas_audio = (opcao == "s")

    pasta = input("Nome da pasta de destino (padrão = downtube/downloads): ").strip()
    if not pasta:
        pasta = "downloads"

    baixar_youtube(url, destino=pasta, apenas_audio=apenas_audio)
