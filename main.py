import os
folder = os.getenv('MAKEFUN_INPUT_DIR','/input')
file = next(s for s in os.listdir(folder) if s.endswith('.in'))
src = open(os.path.join(folder,file),'rb')
dst = open(os.path.join(os.getenv('MAKEFUN_OUTPUT_DIR','/output'),file[:-3]+'.out'),'wb')
data = src.read().rstrip()
tokens = data.translate(bytes.maketrans(b'abcdefghijklmnopqrstuvwxyz',b' '*26)).split()
letters = data.translate(None,b'0123456789')
chars = [bytes([i]) for i in range(123)]
dst.write(b''.join([chars[c]*int(n) for c,n in zip(letters,tokens)])+b'\n')
