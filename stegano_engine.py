from PIL import Image
from typing import Generator, Tuple
from pathlib import Path

class SteganographyEngine:
    """
    Classe responsável pela lógica de esconder e revelar mensagens em imagens
    usando a técnica LSB (Least Significant Bit).
    """

    def __init__(self):
        # Podes adicionar configurações aqui (ex: encoding type)
        self.encoding = 'utf-8'
        self.delimiter = '#####'

    def _message_to_binary(self, message: str) -> str:
        """
        Converter a string da mensagem numa string de bits (ex: 'A' -> '01000001')
        """

        # add delimitador
        full_message = message + self.delimiter

        # gerar lista de bits formatado com 8 posicoes
        binary_list = [format(ord(char), '08b') for char in full_message]

        # lista gigante
        return ''.join(binary_list)

    def _binary_to_message(self, binary_data: str) -> str:
        """
        Converter a string de bits de volta para texto.
        """
        all_bytes = []

        # itera a sting de 8 em 8
        for i in range(0, len(binary_data), 8):
            # pega os 8 bits
            byte = binary_data[i:i+8]

            #se sobrar pedaço menor que 8 bits -> erro
            if len(byte) < 8:
                raise ValueError("Binary data is not a multiple of 8 bits")

            # converte os bits para char
            all_bytes.append(chr(int(byte, 2)))

        # junta todos os chars
        full_text = ''.join(all_bytes)

        # extrai apenas mensagem ate ao delimitador
        if self.delimiter in full_text:
            return full_text.split(self.delimiter)[0]
        else:
            raise ValueError("Delimiter not found in binary data: " + full_text)

    def encode(self, image_path: Path, message: str, output_path: Path) -> None:
        """
        Esconde a mensagem na imagem fornecida e guarda o resultado.

        Args:
            image_path (Path): Caminho da imagem original.
            message (str): Texto a esconder.
            output_path (Path): Caminho para salvar a imagem alterada.
        
        Raises:
            ValueError: Se a mensagem for demasiado longa para a imagem.
            FileNotFoundError: Se a imagem original não existir.
        """
        # 1. Abrir a imagem com Image.open(image_path).
        # 2. Validar se a imagem suporta a mensagem (ver Dica Thales abaixo).
        # 3. Converter a mensagem para binário (_message_to_binary).
        # 4. Iterar sobre os pixéis e alterar o LSB de cada canal (R, G, B) 
        #          para corresponder aos bits da mensagem.
        # 5. Salvar a nova imagem em output_path.
        pass

    def decode(self, image_path: Path) -> str:
        """
        Recupera a mensagem escondida numa imagem.

        Args:
            image_path (Path): Caminho da imagem com a mensagem.

        Returns:
            str: A mensagem descodificada.
        """
        # TODO: 1. Abrir a imagem.
        # TODO: 2. Extrair o LSB de cada canal de cada pixel.
        # TODO: 3. Juntar os bits até encontrar o delimitador de fim de mensagem.
        # TODO: 4. Converter os bits para texto (_binary_to_message).
        pass