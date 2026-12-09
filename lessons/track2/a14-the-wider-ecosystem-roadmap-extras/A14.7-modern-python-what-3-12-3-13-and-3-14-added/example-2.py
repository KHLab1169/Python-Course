import annotationlib

class Team:
    def lead(self) -> Person:          # Person is defined below: no quotes needed in 3.14
        return self.members[0]

class Person:
    name: str
    team: Team | None = None

print(annotationlib.get_annotations(Team.lead))
print(annotationlib.get_annotations(Team.lead, format=annotationlib.Format.STRING))
print(Person.__annotations__)

def broken(x: NoSuchType) -> int:      # fine until someone asks for the values
    return 1
fr = annotationlib.get_annotations(broken, format=annotationlib.Format.FORWARDREF)
print(type(fr["x"]).__name__, fr["x"].__forward_arg__, fr["return"])