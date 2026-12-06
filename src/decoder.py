import cv2

def ler_qr_code(caminho_imagem):
    imagem = cv2.imread(caminho_imagem)
    if imagem is None:
        raise ValueError("Não foi possível ler a imagem. Verifique o caminho fornecido.")
    dados, cantos, _ = cv2.QRCodeDetector().detectAndDecode(imagem)
    return dados
if __name__ == "__main__":
    dados = ler_qr_code('samples/teste.png')
    print(dados)