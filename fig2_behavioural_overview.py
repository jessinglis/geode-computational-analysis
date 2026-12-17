"""
Fig 2 - Behavioural overview of GEODE
task performance

Panel E: Rolling average accuracy
across trials for each group

Panel F: Psychometric curves showing
accuracy as a function of flash
difference

Reimplemented in Python from the
original R analysis by Chakravarty
et al. (2026)
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import pyreadr  # reads .RData files

# load the preprocessed dataset
result = pyreadr.read_r(
    "preprocessed_data.RData"
)
alldata = result["alldata"]

# keep only first time players who passed the performance criteria
main = alldata[
    (alldata["game_version"] == "ft")
    & (alldata["srs_normal"] == 1)
    & (alldata["above_crit"] == 1)
].copy()

# panel E (rolling accuracy)

WINDOW = 50

def rolling_accuracy(group_df):
    """Rolling mean accuracy per
    participant, then average across
    participants."""
    participant_rolls = []
    for _, pdata in group_df.groupby(
        "username"
    ):
        pdata = pdata.sort_values("trial")
        # sliding window mean of score
        roll = (
            pdata["score"]
            .rolling(window=WINDOW,
                     min_periods=1)
            .mean()
        )
        participant_rolls.append(roll)
    # average across all participants
    all_rolls = pd.concat(
        participant_rolls, axis=1
    )
    return all_rolls.mean(axis=1)

fig, axes = plt.subplots(1, 2,
    figsize=(12, 5))

for group_name, group_df in main.groupby(
    "binary_group"
):
    rolling = rolling_accuracy(group_df)
    axes[0].plot(
        rolling.values,
        label=group_name
    )

axes[0].set_xlabel("Trial")
axes[0].set_ylabel("Accuracy")
axes[0].set_title(
    f"Rolling average accuracy "
    f"(window={WINDOW})"
)
axes[0].legend()

# panel F (psychometric curves)
# group by absolute flash difference to see how accuracy scales with trial difficulty

psych = (
    main
    .assign(
        abs_dflash=lambda d:
            d["dflash"].abs()
    )
    .groupby(["binary_group",
              "abs_dflash"])
    ["score"]
    .mean()
    .reset_index()
)

for group_name, gdata in psych.groupby(
    "binary_group"
):
    axes[1].plot(
        gdata["abs_dflash"],
        gdata["score"],
        marker="o",
        label=group_name
    )

axes[1].set_xlabel("Cue difference")
axes[1].set_ylabel("Accuracy")
axes[1].set_title("Psychometric curves")
axes[1].legend()

plt.tight_layout()
plt.savefig("fig2_output.png", dpi=150)
plt.show()