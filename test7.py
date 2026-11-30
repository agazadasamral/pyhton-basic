children = int(input("usaq sayini daxil et:"))
pencils = int(input("qelem sayini daxil et:"))

per_child = pencils // children
remaining_pencils = pencils % children

print("her usaqa qelem sayi:", per_child)
print("qalan qelem sayi:", remaining_pencils)