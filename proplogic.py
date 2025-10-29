class Proposition:
    def __init__(self, name, value=None):
        self.name = name
        self.value = value

    def negate(self):
        return Proposition(f"¬{self.name}", not self.value)

    def __or__(self, other):
        return Proposition(f"({self.name} ∨ {other.name})", self.value or other.value)

    def __and__(self, other):
        return Proposition(f"({self.name} ∧ {other.name})", self.value and other.value)

    def __repr__(self):
        return self.name


def modus_ponens(p, p_implies_q):
    if p.value and p_implies_q.value is not None:
        return Proposition("You will get a grade", True)
    return Proposition("You will get a grade", False)


def modus_tollens(not_q, p_implies_q):
    if not_q.value and p_implies_q.value is not None:
        return Proposition("You are not in the class", True)
    return Proposition("You are not in the class", False)


def disjunctive_syllogism(p_or_q, not_p):
    if not_p.value and p_or_q.value is not None:
        return Proposition("You will get a grade", True)
    return Proposition("You will get a grade", False)


in_class = Proposition("You are in the class", True)
grade = Proposition("You will get a grade", False)
not_grade = grade.negate()
class_implies_grade = Proposition("You are in the class → You will get a grade", None)

result_mponens = modus_ponens(in_class, class_implies_grade)
print("Modus Ponens Result:", result_mponens)

result_mtollens = modus_tollens(not_grade, class_implies_grade)
print("Modus Tollens Result:", result_mtollens)

class_or_grade = in_class | grade
result_ds = disjunctive_syllogism(class_or_grade, in_class.negate())
print("Disjunctive Syllogism Result:", result_ds)
