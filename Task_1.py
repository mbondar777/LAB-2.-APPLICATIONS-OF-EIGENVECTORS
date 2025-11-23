import numpy as np
def eigen(matrix):
    eigenvalues, eigenvectors = np.linalg.eig(matrix)
    real_eigenvalues = np.real(eigenvalues)
    real_eigenvectors = np.real(eigenvectors)

    print("Eigenvalues: ", real_eigenvalues)
    print("Eigenvectors: ", real_eigenvectors)

    for i in range(len(matrix)):
        v = real_eigenvectors[:,i]
        lam = real_eigenvalues[i]

        x=np.dot(matrix,v)
        y=lam*v

        if np.allclose(x, y):
            print(f"Vector {i+1}: A⋅v=λ⋅v")
        else:
            print(f"Vector {i+1}: A⋅v!=λ⋅v")

    return real_eigenvalues, real_eigenvectors

matrix = np.array([[1, 0], [0, 1]])
eigen(matrix)