import argparse
import sys
from pathlib import Path
from stegano_engine import SteganographyEngine

def main():
    parser = argparse.ArgumentParser(description="SteganoCLI: Esconder texto em imagens.")
    
    # Cria subcomandos: 'hide' e 'reveal'
    subparsers = parser.add_subparsers(dest='command', required=True)

    # Subcomando Hide
    hide_parser = subparsers.add_parser('hide', help='Esconder uma mensagem')
    hide_parser.add_argument('image', type=Path, help='Caminho da imagem original (PNG)')
    hide_parser.add_argument('--message', '-m', type=str, required=True, help='Mensagem a esconder')
    hide_parser.add_argument('--output', '-o', type=Path, default=Path('output.png'), help='Caminho de saída')

    # Subcomando Reveal
    reveal_parser = subparsers.add_parser('reveal', help='Ler mensagem de uma imagem')
    reveal_parser.add_argument('image', type=Path, help='Caminho da imagem com segredo')

    args = parser.parse_args()
    engine = SteganographyEngine()

    try:
        if args.command == 'hide':
            print(f"A esconder mensagem em {args.image}...")
            engine.encode(args.image, args.message, args.output)
            print(f"Sucesso! Imagem salva em {args.output}")

        elif args.command == 'reveal':
            print(f"A ler mensagem de {args.image}...")
            secret = engine.decode(args.image)
            print(f"Mensagem recuperada: {secret}")

    except Exception as e:
        # Tratamento de erro elegante para o utilizador final
        print(f"Erro: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()