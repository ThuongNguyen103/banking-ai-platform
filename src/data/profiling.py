def dataset_overview(df, name):

    print("=" * 50)
    print(f"DATASET: {name}")
    print("=" * 50)

    print("SHAPE:")
    print(df.shape)

    print("\nDTYPES:")
    print(df.dtypes)

    print("\nMISSING:")
    print(df.isnull().sum())

    print("\nDUPLICATES:")
    print(df.duplicated().sum())

    print("\nHEAD:")
    print(df.head())