import pandas as pd

from sklearn.cluster import KMeans

from sklearn.decomposition import PCA


def train_persona_clustering(
    customer_ids,
    X_scaled,
    n_clusters=6
):

    print(
        "\nTraining persona clustering...\n"
    )

    model = KMeans(

        n_clusters=n_clusters,

        random_state=42,

        n_init=20
    )

    clusters = model.fit_predict(
        X_scaled
    )

    # PCA FOR VISUALIZATION
    pca = PCA(n_components=2)

    pca_components = pca.fit_transform(
        X_scaled
    )

    results = pd.DataFrame({

        "CUSTOMER_NUMBER":
        customer_ids,

        "persona_cluster":
        clusters,

        "pca_1":
        pca_components[:, 0],

        "pca_2":
        pca_components[:, 1]
    })

    print(
        "Persona clustering completed."
    )

    return model, results