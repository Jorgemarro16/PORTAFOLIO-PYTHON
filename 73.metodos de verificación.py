set_a = set(range(10))
set_b = {2,3}
set_c = {6,7}
print(set_b.issubset(set_a))
print(set_a.issuperset(set_b))
print(set_a.isdisjoint(set_b))