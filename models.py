
class Suspect:

    def __init__(self, id, name, role, icon,
                 background, statement, alibi, image):

        self.id = id
        self.name = name
        self.role = role
        self.icon = icon
        self.background = background
        self.statement = statement
        self.alibi = alibi
        self.image = image


class Evidence:

    def __init__(self, id, title, evidence_type,
                 description, observation, points,
                 hint, suspect_id=None):

        self.id = id
        self.title = title
        self.evidence_type = evidence_type
        self.description = description
        self.observation = observation
        self.points = points
        self.hint = hint
        self.suspect_id = suspect_id


class Case:

    def __init__(self, id, name, description,
                 suspects, evidence, culprit):

        self.id = id
        self.name = name
        self.description = description
        self.suspects = suspects
        self.evidence = evidence
        self.culprit = culprit


class Detective:

    def __init__(self, name):
        self.name = name
        self.score = 0

    def check_verdict(self, selected, correct):

        if selected == correct:
            self.score = 100
            return True

        self.score = 0
        return False
