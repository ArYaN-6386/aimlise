import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_breast_cancer
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

df = load_breast_cancer(as_frame=True).data
print("Dataset Overview:", df.head(), sep="\n")
X_scaled = StandardScaler().fit_transform(df)
kmeans = KMeans(n_clusters=2, random_state=42, n_init=10)
clusters = kmeans.fit_predict(X_scaled)
pca = PCA(n_components=2)
points = pca.fit_transform(X_scaled)
centers = pca.transform(kmeans.cluster_centers_)

plt.figure(figsize=(8, 6))
sns.scatterplot(x=points[:, 0], y=points[:, 1], hue=clusters, palette="viridis", s=80)
plt.scatter(centers[:, 0], centers[:, 1], c="red", marker="X", s=200, label="Centroids")
plt.xlabel("PCA Component 1")
plt.ylabel("PCA Component 2")
plt.title("K-Means Clustering Visualization")
plt.legend()
plt.show()
print("Cluster Centers (Original Scaled Data):", kmeans.cluster_centers_, sep="\n")
