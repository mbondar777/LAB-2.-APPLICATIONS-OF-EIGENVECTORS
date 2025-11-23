import numpy as np

def encrypt_message(message, key_matrix):
    message_vector = np.array([ord(char) for char in message])
    eigenvalues, eigenvectors = np.linalg.eig(key_matrix)
    diagonalized_key_matrix = np.dot(np.dot(eigenvectors, np.diag(eigenvalues)), np.linalg.inv(eigenvectors))
    encrypted_message = np.dot(diagonalized_key_matrix, message_vector)
    return encrypted_message

def decrypt_message(encrypted_message, key_matrix):
    eigenvalues, eigenvectors = np.linalg.eig(key_matrix)
    inverse_diagonalized_matrix = np.dot(np.dot(eigenvectors, np.diag(1/eigenvalues)), np.linalg.inv(eigenvectors))
    decrypted_vector = np.dot(inverse_diagonalized_matrix, encrypted_message)
    decrypted_text = ""
    for i in decrypted_vector:
        decrypted_text += chr(int(np.round(np.real(i))))
    return decrypted_text

message = "Hello, World!"
key_matrix = np.random.randint(0, 256, (len(message), len(message)))
encrypted_message = encrypt_message(message, key_matrix)
decrypted_message = decrypt_message(encrypted_message, key_matrix)
print("Original message:", message)
print("Encrypted message:", encrypted_message)
print("Decrypted message:", decrypted_message)
