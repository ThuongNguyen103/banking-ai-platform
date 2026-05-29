from functools import reduce
import pandas as pd


def merge_features(feature_dfs):

    final_df = reduce(

        lambda left, right:

        pd.merge(
            left,
            right,
            on="CUSTOMER_NUMBER",
            how="left"
        ),

        feature_dfs
    )

    return final_df