from sympy import symbols, And, Implies, satisfiable

john_likes_peanuts = symbols("john_likes_peanuts")
food_peanuts = symbols("food_peanuts")
alive_anil = symbols("alive_anil")
eats_anil_peanuts = symbols("eats_anil_peanuts")
eats_harry_peanuts = symbols("eats_harry_peanuts")

knowledge_base = And(
    Implies(food_peanuts, john_likes_peanuts),
    food_peanuts,
    Implies(And(eats_anil_peanuts, alive_anil), food_peanuts),
    Implies(eats_anil_peanuts, eats_harry_peanuts)
)

print("Knowledge Base:")
print(knowledge_base)

john_likes_check = satisfiable(knowledge_base.subs({food_peanuts: True}))
print("\nDoes John like peanuts?", john_likes_check)
