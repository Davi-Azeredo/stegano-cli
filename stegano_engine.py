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

        # abrir imagem e garantir modo RGB
        with Image.open(image_path) as img:
            img = img.convert('RGB')
            # bota pixel na memoria
            pixels = list(img.getdata())

            width, height = img.size

            # prepara mensagtem
            binary_message = self._message_to_binary(message)
            num_bits_needed = len(binary_message)
            total_pixels = width * height
            
            max_cap = total_pixels * 3

            # validacao
            if num_bits_needed > max_cap:
                raise ValueError(
                    f"Mensagem demasiado grande! Necessários: {num_bits_needed} bits, "
                    f"Disponíveis: {max_cap} bits. Tente uma mensagem menor ou imagem maior."
                )

            print(f"A esconder {num_bits_needed} bits em {width}x{height} pixeis...")
            
            # processo de esteganografia
            bit_iterator = iter(binary_message)

            new_pixels = []

            for pixel in pixels:
                r, g, b = pixel
                current_pixel_channels = [r, g, b]
                
                # 0 - R, 1 - G, 2 - B
                for i in range(3):
                    try:
                        #proximo bit da mensagem
                        bit = next(bit_iterator)

                        # (Valor & 11111110) | Bit
                        current_pixel_channels[i] = (current_pixel_channels[i] & ~1 | int(bit))
                    except StopIteration:
                        break

                new_pixels.append(tuple(current_pixel_channels))

            # criar nova imagem
            new_img = Image.new('RGB', image.size)
            new_img.putdata(new_pixels)

            # salvar imagem
            new_img.save(output_path)
            print(f"Imagem salva em {output_path}")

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