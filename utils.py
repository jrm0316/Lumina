import hashlib

def gerar_id_video(caminho_arquivo):

    with open(caminho_arquivo, "rb") as f:
        return hashlib.md5(
            f.read()
        ).hexdigest()