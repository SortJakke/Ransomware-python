from cryptography.fernet import Fernet
import os

#1. Carregar a chave salva
def load_key():
  return open("encrypt_key.key", "rb").read()

#2. descriptografar um único arquivo
def decrypt_file(archive, encrypt_key):
  f = Fernet(encrypt_key)
  with open(archive, "rb") as file:
    data = file.read()
    decrypt_data = f.decrypt(data)
  with open(archive, "wb") as file:
    file.write(decrypt_data)

#3. Encontrar arquivos para descriptografar
def seek_files(directory):
  path_list = []
  for root, _, files in os.walk(directory):
    for name in files:
      rootpath = os.path.join(root, name)
      if name != "ransomware.py" and not name.endswith(".key"):
        path_list.append(rootpath)
  return path_list

#4 Execução principal
def main():
  key = load_key()
  files = seek_files("test_files")
  for file in files:
    decrypt_file(file, key)
  print("Arquivos restaurados com sucesso!")

if __name__== "__main__":
  main()