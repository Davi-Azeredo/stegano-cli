from stegano_engine import SteganographyEngine

engine = SteganographyEngine()
texto = "Ola Thales"
bits = engine._message_to_binary(texto)
print(f"Bits: {bits}")
# Deve imprimir uma série de 0s e 1s

recuperado = engine._binary_to_message(bits)
print(f"Recuperado: {recuperado}")
# Deve imprimir "Ola Thales"