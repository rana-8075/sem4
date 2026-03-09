import matplotlib.pyplot as plt
from sklearn.linear_model import LogisticRegression
import numpy as np
X=np.array([[1,5],[2,6],[3,5],[4,7],[5,8]])
Y=np.array([0,0,0,1,1,1])
model=LogisticRegression()
model.fit(X,Y)
plt.scatter(X[Y==0][:,0],X[Y==0][:,1],color='red',label='Fail')
plt.scatter(X[Y==1][:,0],X[Y==1][:,1],color='green',label='Pass')
plt.xlabel("Hours Studied")
plt.ylabel("Hours Slept")
plt.title("Binary Classification Example")
plt.legend()
plt.show()