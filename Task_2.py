import numpy as np
from matplotlib.image import imread
import matplotlib.pyplot as plt
from sklearn.decomposition import PCA

image_raw = imread('image.png')
print(image_raw.shape)

plt.imshow(image_raw)
plt.show()

image_sum = image_raw.sum(axis=2)
print(image_sum.shape)
image_bw = image_sum/image_sum.max()
print(image_bw.shape)

plt.imshow(image_bw, cmap='gray')
plt.show()


pca = PCA()
pca.fit(image_bw)

cumsum = np.cumsum(pca.explained_variance_ratio_)
d = np.argmax(cumsum >= 0.95) + 1

print(f"Number of components needed to cover 95% of the variance: {d}")

plt.plot(cumsum)
plt.xlabel("Principal components")
plt.ylabel("Cumulative Explained variance")
plt.title("Cumulative Explained Variance explained by the components")
plt.axhline(y=0.95, color='red', linestyle="dashed")
plt.axvline(x=d, color='black', linestyle="dashed")
plt.show()


pca_95 = PCA(n_components=d)

image_compressed = pca_95.fit_transform(image_bw)
image_reconstructed = pca_95.inverse_transform(image_compressed)

plt.imshow(image_reconstructed, cmap='gray')
plt.title(f"Components: {d}")
plt.show()


number_components = [5, 15, 25, 75, 100, 170]
for i, n in enumerate(number_components):
    pca = PCA(n_components=n)

    image_compressed = pca.fit_transform(image_bw)
    image_reconstructed = pca.inverse_transform(image_compressed)

    plt.subplot(2, 3, i + 1)
    plt.imshow(image_reconstructed, cmap='gray')
    plt.title(f"Components: {n}")

plt.tight_layout()
plt.show()