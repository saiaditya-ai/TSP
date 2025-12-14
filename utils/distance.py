import numpy as np
def dist_matrix(points):
    return np.linalg.norm(points[:,None]-points[None,:],axis=2)
