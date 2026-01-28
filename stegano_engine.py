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

    def _message_to_binary(self, message: str) -> str:
        """
        TODO: Converter a string da mensagem numa string de bits (ex: 'A' -> '01000001').
        Dica: Usa as funções ord(), format() e join().
        Não te esqueças de adicionar um delimitador no fim para saber onde a mensagem acaba.
        """
        pass

    def _binary_to_message(self, binary_data: str) -> str:
        """
        TODO: Converter a string de bits de volta para texto.
        Dica: Corta a string em blocos de 8 bits e usa chr().
        """
        pass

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
        # TODO: 1. Abrir a imagem com Image.open(image_path).
        # TODO: 2. Validar se a imagem suporta a mensagem (ver Dica Thales abaixo).
        # TODO: 3. Converter a mensagem para binário (_message_to_binary).
        # TODO: 4. Iterar sobre os pixéis e alterar o LSB de cada canal (R, G, B) 
        #          para corresponder aos bits da mensagem.
        # TODO: 5. Salvar a nova imagem em output_path.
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