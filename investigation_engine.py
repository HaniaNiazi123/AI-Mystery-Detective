
import pandas as pd
import numpy as np


class InvestigationEngine:

    def __init__(self, case):
        self.case = case
        self.results = []
        self.contradictions = []

    def analyse_evidence(self):

        scores = []

        for suspect in self.case.suspects:

            score = 0
            reasons = []

            for evidence in self.case.evidence:

                if evidence.suspect_id == suspect.id:
                    score += evidence.points
                    reasons.append(
                        f"{evidence.title}: {evidence.observation}"
                    )

            if suspect.id == 4:
                score += 2
                reasons.append(
                    "Maintenance technician Michael Brown reported seeing "
                    "an employee with a blue event folder near the display."
                )

            if suspect.id == 4:
                score += 3
                reasons.append(
                    "Emma claimed she was in the preparation room, but her "
                    "assigned badge was recorded near the display."
                )

                self.contradictions.append(
                    "Emma Wilson's claimed location conflicts with "
                    "the security access record."
                )

            scores.append({
                "Suspect": suspect.name,
                "Score": score,
                "Reasons": reasons
            })

        score_array = np.array(
            [item["Score"] for item in scores]
        )

        highest_score = (
            np.max(score_array) if len(score_array) > 0 else 0
        )

        self.results = pd.DataFrame(scores)

        self.results = self.results.sort_values(
            by="Score",
            ascending=False
        ).reset_index(drop=True)

        return self.results, highest_score

    def get_contradictions(self):
        return self.contradictions

    def get_explanation(self):
        return (
            "The investigation engine compared suspect information "
            "with security records, witness observations and visitor "
            "notes. It used rule-based reasoning and evidence scores "
            "to rank the suspects."
        )
