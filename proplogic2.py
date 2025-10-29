print("PROPOSITION 1")

def conjunction(p, q):
    return p and q

def implication(p, q):
    return not p or q

print("p q r a")
for p in [True, False]:
    for q in [True, False]:
        for r in [True, False]:
            a = implication(conjunction(p, q), r)
            print(p, q, r, a)

print("********************")
print("PROPOSITION 2")

print("p q r a")
for p in [True, False]:
    for q in [True, False]:
        for r in [True, False]:
            a = conjunction(implication(p, q), implication(p, r))
            print(p, q, r, a)

print("********************")
print("PROPOSITION 3")

print("p q r a")
for p in [True, False]:
    for q in [True, False]:
        for r in [True, False]:
            a = implication(p, conjunction(q, r))
            print(p, q, r, a)

print("********************")
print("PROPOSITION 4")

stmt = "For all x, P(x)."

def P(x):
    return x + 1 > x

forall = True
for x in [-2, -1, 0, 1, 2]:
    if P(x) == False:
        forall = False

print(stmt)
print(forall)

print("********************")
print("PROPOSITION 5")

stmt = "There exists an x, such that P(x)."

def P(x):
    return x**2 == 4

exists = False
for x in [-2, -1, 0, 1, 2]:
    if P(x):
        exists = True

print(stmt)
print(exists)
