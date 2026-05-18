import torch

A = torch.rand(3, 3)
print(A)

B = torch.tensor([10, 20, 30])
print(B)

soma = A + B
print(soma)

multiplicacao = torch.matmul(A, A)
print(multiplicacao)