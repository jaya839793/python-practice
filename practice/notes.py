#Notes problem

money = int(input("Enter amount: "))

notes500 = money // 500
rest = money % 500

notes100 = rest // 100
rest = rest % 100

notes10 = rest // 10

print(notes500, notes100, notes10)