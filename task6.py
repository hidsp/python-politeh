# vvodim koordinaty kletok
x1 = int(input())
y1 = int(input())
x2 = int(input())
y2 = int(input())

# tyt delayem proverky na hod
# x1 == x2 ili y1 == y2 eto po pryamoy 
# abs(x1 - x2) == abs(y1 - y2) eto po diagonali (cherez modul)
if x1 == x2 or y1 == y2 or abs(x1 - x2) == abs(y1 - y2):
    # esli hot' odno sovpalo - znachit popadet
    print("YES")
else:
    # inache ne b'et
    print("NO")