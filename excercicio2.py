import torch

tensor_1d = torch.arange(24)
print(tensor_1d)

tensor_3d = tensor_1d.view(2, 3, 4)
print(tensor_3d)

tensor_flat = tensor_3d.flatten()
print(tensor_flat)