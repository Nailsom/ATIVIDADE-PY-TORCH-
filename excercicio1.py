import torch

tensor_uns = torch.ones(4, 4)
print(tensor_uns)

print(tensor_uns.dtype)

tensor_inteiro = tensor_uns.to(torch.int32)
print(tensor_inteiro)
print(tensor_inteiro.dtype)