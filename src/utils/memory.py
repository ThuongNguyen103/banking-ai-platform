def memory_usage(df, name):

    memory = (
        df.memory_usage(deep=True)
        .sum() / 1024**2
    )

    print(
        f"{name}: {memory:.2f} MB"
    )