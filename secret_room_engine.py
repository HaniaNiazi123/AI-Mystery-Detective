
import pandas as pd
import numpy as np


class SecretRoomInvestigationEngine:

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

            # Witness reasoning for Grace Mitchell
            if suspect.id == 4:

                score += 2
                reasons.append(
                    "Lily Carter noticed a maintenance technician "
                    "carrying a toolbox near the basement corridor."
                )

                score += 3
                reasons.append(
                    "Grace claimed she was repairing basement lighting, "
                    "but the evidence connects her with the hidden doorway."
                )

                self.contradictions.append(
                    "Grace Mitchell's statement conflicts with "
                    "the witness observations and access record."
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
            "The investigation engine compared maintenance "
            "access records, physical clues, witness observations "
            "and suspect statements. It used rule-based reasoning "
            "and evidence scores to rank the suspects."
        )
