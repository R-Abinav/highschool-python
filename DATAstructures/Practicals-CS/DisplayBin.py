import pickle
f1 = open('BOOK.dat','rb')
try:
   while True:
       e = pickle.load(f1)
       print(e)
except:
    f1.close()