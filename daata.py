import matplotlib.pyplot as plt
from sklearn.cluster import  KMeans
X=[[1,2],[1.5,1.8],[5,8],[8,8],[1,0.6],[9,11],[8,2],[10,2],[9,3]]
Kmeans=KMeans(n_clusters=3,random_state=0)
Kmeans.fit(X)
labels=Kmeans.labels_
plt.scatter( [X[0]for X in X], [X[1] for X in X],c=labels,cmap='viridis')
centroids=Kmeans.cluster_centers_
plt.scatter(centroids[:,0],centroids[:,1],s=200,c='red',marker='X')
plt.title("Simple K-Means Clustering")
plt.xlabel("X Axis")
plt.ylabel("Y Axis")
plt.show()
