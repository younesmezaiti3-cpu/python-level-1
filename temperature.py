
# Online Python - IDE, Editor, Compiler, Interpreter

m1=int(input("saiait la une valeur de temperature:"))
m2=int(input("saisit la 2 valeur de temperature:"))
m3=int(input("saisuit la 3 valeur de temperature:"))

t=m1+m2+m3/3

if t>10 and t<15 :
  print("la temperature du jour est:",t,"portez seulement un pule chaud sans veste")
elif t>0 and t<10 :
  print("la temprrature du jour est:",t,"il faut porter une veste chaude")
elif t<0 :
    print("latemperature du jour est:",t,"il faut rester a la maison")
else :
   print("la temperature du jour est:",t,"profitez d'une belle journe")
