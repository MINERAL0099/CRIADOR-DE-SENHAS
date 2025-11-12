import random
ele = '-_+=@#$%¨&*()><:;QWERTYUIOPASDFGHJKLZXCVBNM1234567890'
pass_length = int(input('Escolha quantos caracteris você queira na sua senha:'))
passaword = ""
for i in range(pass_length):
  passaword += random.choice(ele)
print(passaword)
