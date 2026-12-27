
import pandas as pd
import numpy as np


class GalleryInvestigationEngine:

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

            # Witness reasoning for Isabella Moore
            if suspect.id == 4:

                score += 2
                reasons.append(
                    "Emily Carter noticed a restoration assistant "
                    "near the gallery's side entrance."
                )

                score += 3
                reasons.append(
                    "Isabella claimed she stayed in the restoration "
                    "room, but the evidence connects her with activity "
                    "near the restricted corridor."
                )

                self.contradictions.append(
                    "Isabella Moore's statement conflicts with "
                    "the witness observations and gallery evidence."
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
            "The investigation engine compared restoration "
            "access records, physical evidence, security "
            "observations and witness statements. It used "
            "rule-based reasoning and evidence scores to "
            "rank the suspects."
        )
