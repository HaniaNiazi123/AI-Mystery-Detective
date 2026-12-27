
import pandas as pd
import numpy as np


class ManuscriptInvestigationEngine:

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

            # Witness reasoning for Olivia Parker
            if suspect.id == 4:
                score += 2
                reasons.append(
                    "Mia Thompson noticed an archive assistant "
                    "carrying a large document folder."
                )

                score += 3
                reasons.append(
                    "Olivia claimed she stayed in the preparation "
                    "area, but her staff card was recorded near "
                    "the storage corridor."
                )

                self.contradictions.append(
                    "Olivia Parker's statement conflicts with "
                    "the archive access record."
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
            "The investigation engine compared archive access "
            "records, physical evidence, witness observations "
            "and suspect statements. It used rule-based reasoning "
            "and evidence scores to rank the suspects."
        )
